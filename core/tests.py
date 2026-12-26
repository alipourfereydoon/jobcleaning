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
