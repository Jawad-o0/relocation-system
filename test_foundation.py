import tempfile
import unittest
from pathlib import Path
from werkzeug.security import generate_password_hash
from portal import create_app
from portal.db import get_db
from portal.scoring import rank_destinations

class FoundationTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.app = create_app({'TESTING': True, 'SECRET_KEY': 'test-only', 'DATABASE': str(Path(self.tmp.name) / 'test.sqlite')})
        with self.app.app_context():
            get_db().executescript(Path('portal/schema.sql').read_text())
            for role in ['customer', 'owner', 'reviewer']:
                get_db().execute('INSERT INTO users(email,password_hash,role) VALUES(?,?,?)', (role+'@example.test', generate_password_hash('TestPass123'), role))
            get_db().commit()
        self.client = self.app.test_client()

    def tearDown(self):
        self.tmp.cleanup()

    def post(self, url, data):
        self.client.get('/login')
        with self.client.session_transaction() as s:
            token=s['csrf']
        return self.client.post(url, data={**data, 'csrf':token})

    def test_signup_cannot_create_staff(self):
        r=self.post('/signup', {'email':'new@example.test','password':'TestPass123','role':'owner'})
        self.assertEqual(r.status_code,302)
        with self.app.app_context():
            u=get_db().execute('SELECT * FROM users WHERE email=?',('new@example.test',)).fetchone()
            self.assertEqual(u['role'],'customer')
            self.assertNotEqual(u['password_hash'],'TestPass123')

    def test_duplicate_and_invalid_signup(self):
        for email,password in [('bad','TestPass123'),('new@example.test','short'),('CUSTOMER@example.test','TestPass123')]:
            self.assertEqual(self.post('/signup',{'email':email,'password':password}).status_code,200)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM users').fetchone()[0],3)

    def test_roles_are_checked_on_server(self):
        for role in ['customer','owner','reviewer']:
            self.assertEqual(self.post('/login',{'email':role+'@example.test','password':'TestPass123'}).status_code,302)
            for target in ['customer','owner','reviewer']:
                self.assertEqual(self.client.get('/'+target+'/').status_code,200 if role==target else 403)
            self.post('/logout',{})

    def test_bad_password_and_anonymous_access(self):
        self.assertIn(b'incorrect',self.post('/login',{'email':'customer@example.test','password':'WrongPass123'}).data)
        for role in ['customer','owner','reviewer']:
            self.assertEqual(self.client.get('/'+role+'/').status_code,302)

    def test_csrf_and_logout(self):
        self.assertEqual(self.client.post('/signup',data={'email':'x@example.test','password':'TestPass123'}).status_code,400)
        self.post('/login',{'email':'customer@example.test','password':'TestPass123'})
        self.assertEqual(self.post('/logout',{}).status_code,302)
        self.assertEqual(self.client.get('/customer/').status_code,302)

    def test_staff_cli_and_repeat_initialization(self):
        runner=self.app.test_cli_runner()
        result=runner.invoke(args=['auth','create-staff','--email','staff@example.test','--role','reviewer','--password','TestPass123'])
        self.assertEqual(result.exit_code,0,result.output)
        self.assertEqual(runner.invoke(args=['init-db']).exit_code,0)
        with self.app.app_context():
            self.assertEqual(get_db().execute('SELECT COUNT(*) FROM users').fetchone()[0],4)

class ScoringTests(unittest.TestCase):
    def rules(self):
        return [dict(destination=n,pathway='Demo pathway',education_weight=a,experience_weight=b,language_weight=c) for n,a,b,c in [('Canada',40,30,30),('Australia',30,40,30),('Germany',40,40,20),('New Zealand',30,30,40)]]

    def test_worked_example_and_tie(self):
        result=rank_destinations({'education':4,'experience':3,'language':5},self.rules())
        self.assertEqual([(r['destination'],r['score']) for r in result],[('New Zealand',82.0),('Canada',80.0),('Australia',78.0)])
        result=rank_destinations({'education':5,'experience':5,'language':5},self.rules())
        self.assertEqual([r['destination'] for r in result],['Australia','Canada','Germany'])

    def test_invalid_scoring_inputs(self):
        for ratings in [{'education':6,'experience':3,'language':5},{'education':True,'experience':3,'language':5}]:
            with self.assertRaises(ValueError): rank_destinations(ratings,self.rules())
        for rules in [self.rules()[:2],self.rules()+self.rules()[:1]]:
            with self.assertRaises(ValueError): rank_destinations({'education':4,'experience':3,'language':5},rules)
        rules=self.rules();rules[0]['education_weight']=50
        with self.assertRaises(ValueError):rank_destinations({'education':4,'experience':3,'language':5},rules)

if __name__=='__main__':unittest.main()
