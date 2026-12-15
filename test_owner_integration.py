import tempfile
import unittest
from pathlib import Path
from portal import create_app
from portal.db import get_db

class OwnerIntegrationTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.app=create_app({'TESTING':True,'SECRET_KEY':'test','DATABASE':str(Path(self.tmp.name)/'db')})
        with self.app.app_context():
            db=get_db();db.executescript(Path('portal/schema.sql').read_text())
            for role in ['owner','customer','reviewer']:
                db.execute('INSERT INTO users(email,password_hash,role) VALUES(?,?,?)',(role+'@test.example','unused',role))
            for status in ['Submitted','Draft','Under review','Released']:
                db.execute('INSERT INTO applications(customer_id,full_name,status) VALUES(2,?,?)',('Demo '+status,status))
            db.commit()
        self.client=self.app.test_client()
        self.login(1)
    def tearDown(self):self.tmp.cleanup()
    def login(self,user):
        with self.client.session_transaction() as s:s['user_id']=user;s['csrf']='test-token'
    def post(self,path,data):return self.client.post(path,data={'csrf':'test-token',**data},follow_redirects=True)
    def seed(self):
        result=self.app.test_cli_runner().invoke(args=['owner','seed-scoring'])
        self.assertEqual(result.exit_code,0,result.output)
    def test_dashboard_and_payment(self):
        page=self.client.get('/owner/');self.assertEqual(page.status_code,200)
        self.assertIn(b'Scoring settings',page.data);self.assertIn(b'name="csrf"',page.data)
        response=self.post('/owner/applications/1/payment',{'payment_reference':'DEMO-1'})
        self.assertIn(b'Simulated payment confirmed',response.data)
        self.post('/owner/applications/1/payment',{'payment_reference':'CHANGED'})
        self.post('/owner/applications/2/payment',{'payment_reference':'DRAFT'})
        with self.app.app_context():
            row=get_db().execute('SELECT * FROM applications WHERE id=1').fetchone()
            self.assertEqual(row['payment_reference'],'DEMO-1');self.assertEqual(row['payment_confirmed_by'],1);self.assertTrue(row['payment_confirmed_at'])
            self.assertEqual(get_db().execute('SELECT payment_status FROM applications WHERE id=2').fetchone()[0],'Pending')
        self.assertIn(b'Enter a payment reference',self.post('/owner/applications/1/payment',{'payment_reference':''}).data)
    def test_scoring_save_reject_and_preserve_on_reseed(self):
        self.seed();page=self.client.get('/owner/scoring');self.assertEqual(page.status_code,200)
        self.assertIn(b'name="csrf"',page.data)
        form={f'{k}_weight_{i}':str(v) for i in range(1,5) for k,v in [('education',20),('experience',30),('language',50)]}
        self.assertIn(b'Scoring weights saved',self.post('/owner/scoring',form).data)
        self.seed()
        bad=dict(form);bad['education_weight_1']='99'
        self.assertIn(b'NOT saved',self.post('/owner/scoring',bad).data)
        with self.app.app_context():self.assertEqual([r[0] for r in get_db().execute('SELECT education_weight FROM scoring_rules')],[20]*4)
    def test_access_csrf_and_empty_rules(self):
        self.assertIn(b'configure at least three',self.post('/owner/scoring',{}).data)
        self.assertEqual(self.client.post('/owner/scoring',data={}).status_code,400)
        for user in [2,3]:
            self.login(user)
            self.assertEqual(self.client.get('/owner/scoring').status_code,403)
            self.assertEqual(self.post('/owner/applications/1/payment',{'payment_reference':'X'}).status_code,403)

if __name__=='__main__':unittest.main()
