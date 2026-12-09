#password generator
import random
import string
password=''
l=int(input("Сколько симолов для пароля хотите?"))
while l<8:
	l=int(input('ПОНЯТНО ЖЕ ЧТО МЕНЬШЕ 8 НЕЛЬЗЯ, ЕЩЕ РАЗ ДАВАЙ!!!!!!!!'))

for i in range(l):
      password+=random.choice( list(string.ascii_letters+string.digits+string.punctuation))
print(password)