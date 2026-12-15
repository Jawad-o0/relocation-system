"""Integration checks using temporary databases and fictional PDF uploads."""
import io
import json
import re
import tempfile
import unittest
from pathlib import Path
from portal import create_app
from portal.db import get_db
from portal.reviewer import reason_field

class ReviewerWorkflowTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'DATABASE': str(Path(self.tmp.name)/'db.sqlite')})
        self.app.instance_path = self.tmp.name
        self.client = self.app.test_client()
        with self.app.app_context():
            db=get_db();db.executescript(Path('portal/schema.sql').read_text())
            for role,email in [('customer','customer@example.test'),('customer','other@example.test'),('owner','owner@example.test'),('reviewer','reviewer@example.test')]:
                db.execute('INSERT INTO users(email,password_hash,role) VALUES(?,?,?)',(email,'unused',role))
            db.commit()
        result=self.app.test_cli_runner().invoke(args=['owner','seed-scoring'])
        self.assertEqual(result.exit_code,0,result.output)

    def tearDown(self): self.tmp.cleanup()

    def login(self,user_id):
        with self.client.session_transaction() as s:
            s.clear();s['user_id']=user_id;s['csrf']='test-token'

    def post(self,path,data=None):
        return self.client.post(path,data={'csrf':'test-token',**(data or {})})

    def row(self,sql,args=()):
        with self.app.app_context():
            result=get_db().execute(sql,args).fetchone()
            return dict(result) if result else None

    def sql(self,sql,args=()):
        with self.app.app_context():
            get_db().execute(sql,args);get_db().commit()

    def submitted(self,paid=True):
        self.login(1)
        response=self.post('/customer/applications/new',{'full_name':'Fictional Customer','education':"Bachelor's",'experience_years':'3','language_level':'Proficient','document':(io.BytesIO(b'%PDF-1.4\n%%EOF'),'evidence.pdf')})
        self.assertEqual(response.status_code,302)
        app_id=int(response.location.split('/applications/')[1].split('?')[0])
        self.assertEqual(self.post(f'/customer/applications/{app_id}/submit').status_code,302)
        if paid:
            self.login(3)
            self.assertEqual(self.post(f'/owner/applications/{app_id}/payment',{'payment_reference':f'DEMO-{app_id}'}).status_code,302)
        self.login(4)
        return app_id

    def tokens(self,app_id):
        response=self.client.get(f'/reviewer/applications/{app_id}')
        self.assertEqual(response.status_code,200,response.data)
        return {name: re.search(r'name="'+name+r'" value="([^"]*)"',response.get_data(as_text=True)).group(1) for name in ['draft_token','rules_token']}

    def save(self,app_id,extra=None,tokens=None):
        data={**(tokens or self.tokens(app_id)),'education_rating':'4','experience_rating':'3','language_rating':'5','validation_notes':'Checked sample evidence.','research_notes':'Teacher handout; local demo reference; 15 Dec 2026.'}
        if extra:data.update(extra)
        return self.post(f'/reviewer/applications/{app_id}/save',data)

    def complete_draft(self,app_id):
        self.assertEqual(self.save(app_id).status_code,302)
        assessment=self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,))
        reasons={reason_field(r['destination']):'Reason for '+r['destination'] for r in json.loads(assessment['recommendations'])}
        self.assertEqual(self.save(app_id,reasons).status_code,302)

    def test_complete_workflow_and_locked_report(self):
        app_id=self.submitted()
        self.assertEqual(self.row('SELECT status FROM applications WHERE id=?',(app_id,))['status'],'Submitted')
        self.tokens(app_id) # GET must not mutate status.
        self.assertEqual(self.row('SELECT status FROM applications WHERE id=?',(app_id,))['status'],'Submitted')
        self.complete_draft(app_id)
        self.login(1);self.assertEqual(self.client.get(f'/customer/applications/{app_id}/report').status_code,302)
        self.login(4);token=self.tokens(app_id)
        self.assertEqual(self.post(f'/reviewer/applications/{app_id}/release',token).status_code,302)
        before=self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,))
        self.assertTrue(before['approved_at'])
        self.assertEqual(self.save(app_id,tokens=token).status_code,409)
        self.assertEqual(self.post(f'/reviewer/applications/{app_id}/release',token).status_code,409)
        self.assertEqual(before,self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,)))
        self.login(1)
        report=self.client.get(f'/customer/applications/{app_id}/report')
        self.assertEqual(report.status_code,200)
        for text in [b'New Zealand',b'82.0',b'reviewer@example.test',b'Classroom demonstration']:
            self.assertIn(text,report.data)
        self.post(f'/customer/applications/{app_id}',{'full_name':'Changed'})
        self.assertEqual(self.row('SELECT full_name FROM applications WHERE id=?',(app_id,))['full_name'],'Fictional Customer')
        self.sql('UPDATE scoring_rules SET education_weight=100,experience_weight=0,language_weight=0')
        self.assertEqual(before,self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,)))

    def test_document_permissions_and_headers(self):
        app_id=self.submitted()
        doc=self.row('SELECT * FROM documents WHERE application_id=?',(app_id,))
        for user,status in [(1,200),(2,404),(3,404),(4,200)]:
            self.login(user);r=self.client.get('/documents/'+str(doc['id']))
            self.assertEqual(r.status_code,status)
            if status==200:
                self.assertEqual(r.headers['Cache-Control'],'private, no-store')
                self.assertEqual(r.headers['X-Content-Type-Options'],'nosniff')
                self.assertTrue(r.data.startswith(b'%PDF-'))
            r.close()
        self.sql("UPDATE applications SET status='Draft' WHERE id=?",(app_id,))
        self.login(4);self.assertEqual(self.client.get('/documents/'+str(doc['id'])).status_code,404)
        with self.client.session_transaction() as s:s.clear()
        self.assertEqual(self.client.get('/documents/'+str(doc['id'])).status_code,302)

    def test_unpaid_and_wrong_roles_are_blocked(self):
        app_id=self.submitted(paid=False)
        self.assertEqual(self.client.get(f'/reviewer/applications/{app_id}').status_code,403)
        for action in ['save','release']:
            self.assertEqual(self.post(f'/reviewer/applications/{app_id}/{action}').status_code,409)
        for user in [1,2,3]:
            self.login(user)
            for action in ['save','release']:
                self.assertEqual(self.post(f'/reviewer/applications/{app_id}/{action}').status_code,403)
        self.assertIsNone(self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,)))

    def test_stale_draft_cannot_save_or_release(self):
        app_id=self.submitted();self.complete_draft(app_id)
        old=self.tokens(app_id)
        self.assertEqual(self.save(app_id,{'validation_notes':'Changed in another tab'}).status_code,302)
        for action in ['save','release']:
            self.assertEqual(self.post(f'/reviewer/applications/{app_id}/{action}',old).status_code,409)
        self.assertIsNone(self.row('SELECT approved_at FROM assessments WHERE application_id=?',(app_id,))['approved_at'])

    def test_configuration_change_requires_reload(self):
        app_id=self.submitted();old=self.tokens(app_id)
        self.sql("UPDATE scoring_rules SET education_weight=50,experience_weight=20 WHERE destination='Canada'")
        self.assertEqual(self.save(app_id,tokens=old).status_code,409)
        self.assertIsNone(self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,)))

    def test_reasons_follow_destinations_when_rank_changes(self):
        app_id=self.submitted();self.complete_draft(app_id)
        data={reason_field(name):'Reason for '+name for name in ['New Zealand','Canada','Australia']}
        data.update(education_rating='5',experience_rating='5',language_rating='0')
        self.assertEqual(self.save(app_id,data).status_code,302)
        recs=json.loads(self.row('SELECT recommendations FROM assessments WHERE application_id=?',(app_id,))['recommendations'])
        self.assertEqual(recs[0]['destination'],'Germany');self.assertEqual(recs[0]['reason'],'')
        for r in recs[1:]:self.assertEqual(r['reason'],'Reason for '+r['destination'])
        self.assertEqual(self.post(f'/reviewer/applications/{app_id}/release',self.tokens(app_id)).status_code,400)

    def test_invalid_or_incomplete_assessment_is_not_released(self):
        app_id=self.submitted()
        self.assertEqual(self.save(app_id,{'education_rating':'6'}).status_code,400)
        self.assertIsNone(self.row('SELECT * FROM assessments WHERE application_id=?',(app_id,)))
        self.assertEqual(self.save(app_id,{'validation_notes':''}).status_code,302)
        self.assertEqual(self.post(f'/reviewer/applications/{app_id}/release',self.tokens(app_id)).status_code,400)
        self.assertEqual(self.row('SELECT status FROM applications WHERE id=?',(app_id,))['status'],'Under review')
        self.assertIsNone(self.row('SELECT approved_at FROM assessments WHERE application_id=?',(app_id,))['approved_at'])
        self.assertEqual(self.client.post(f'/reviewer/applications/{app_id}/save',data={}).status_code,400)

    def test_two_applications_and_customer_isolation(self):
        first=self.submitted();second=self.submitted()
        self.assertNotEqual(first,second)
        self.login(2)
        for app_id in [first,second]:
            self.assertEqual(self.client.get(f'/customer/applications/{app_id}').status_code,403)
            self.assertEqual(self.client.get(f'/customer/applications/{app_id}/report').status_code,403)

if __name__=='__main__':unittest.main()
