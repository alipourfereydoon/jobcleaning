from django.test import TestCase
from django.urls import reverse
class HomeI18nTests(TestCase):
 def test_home_default(self): self.assertEqual(self.get('/en/').status_code,200)
 def get(self,u): return self.client.get(u)
 def test_fa(self): self.assertContains(self.get('/fa/'),'کلین ورک')
 def test_de(self): self.assertContains(self.get('/de/'),'Clean Work')
 def test_flags_present(self):
  r=self.get('/en/')
  for f in ('flags/ir.svg','flags/de.svg','flags/gb.svg'): self.assertContains(r,f)
class PagesTests(TestCase):
 def test_all_pages(self):
  for u in ('/en/about/','/en/services/','/en/services/detail/','/en/contact/','/en/coming-soon/','/fa/about/','/de/services/'):
   self.assertEqual(self.client.get(u).status_code,200,u)
 def test_404(self): self.assertEqual(self.client.get('/en/404/').status_code,404)
 def test_contact_post(self):
  r=self.client.post('/en/contact/',{'name':'A','email':'a@b.com','service_type':'1','message':'hi'})
  self.assertEqual(r.status_code,200); self.assertContains(r,'Thank you')
