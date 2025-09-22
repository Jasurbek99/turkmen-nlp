text="josh gosh  "
a=text.split()
a.reverse()
text=' '.join(a)
text=text.replace('sh','ş',1)

a=text.split()
a.reverse()
text=' '.join(a)
print(text)