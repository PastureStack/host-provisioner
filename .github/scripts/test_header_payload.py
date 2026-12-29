import hashlib,importlib.util,pathlib,unittest
s=importlib.util.spec_from_file_location('headers',pathlib.Path(__file__).with_name('verify-header-payload.py'));m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
class Payload(unittest.TestCase):
 def setUp(self):
  self.row='file\t/usr/include/linux/example.h\t'+'a'*64+'\t2f2a2053'
  self.text='package\tlinux-libc-dev:amd64\t7.0.0-44.44\n'+self.row+'\n'
  self.package={'version':'7.0.0-44.44','ownedFileCount':1,'ownedFilesSHA256':hashlib.sha256(('/usr/include/linux/example.h\t'+'a'*64+'\n').encode()).hexdigest()}
 def test_exact_installed_bytes(self):self.assertEqual(m.verify(self.text,self.package)['elfCount'],0)
 def test_unreadable_or_truncated_prefix(self):
  for invalid in ('', '    ', '2f', 'zz123456', '7f454c46', '2f2a205300'):
   with self.subTest(prefix=invalid),self.assertRaises(ValueError):
    m.verify(self.text.replace('2f2a2053',invalid),self.package)
 def test_wrong_version(self):
  with self.assertRaises(ValueError):m.verify(self.text.replace('44.44','38.38'),self.package)
 def test_changed_bytes(self):
  with self.assertRaises(ValueError):m.verify(self.text.replace('a'*64,'b'*64),self.package)
 def test_missing_duplicate_or_executable(self):
  for text in [self.text+self.row+'\n',self.text.replace(self.row,''),self.text.replace('2f2a2053','7f454c46'),self.text.replace('/usr/include/linux/example.h','/boot/vmlinuz')]:
   with self.subTest(text=text),self.assertRaises(ValueError):m.verify(text,self.package)
if __name__=='__main__':unittest.main()
