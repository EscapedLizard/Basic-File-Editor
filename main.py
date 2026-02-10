names= []
phones= []
zips= []

def read():
  for x in range(0,len(names)):
    print(x+1,names[x],phones[x],zips[x])

def add():
  n=input('name to add: ')
  names.append(n)
  p=input('phone number to add: ')
  phones.append(p)
  z=input('zip code to add: ')
  zips.append(z)

def delete():
  read()
  b=input('Which record to delete?: ')
  x=int(b)
  x=x-1
  names.pop(x)
  phones.pop(x)
  zips.pop(x)

def update():
  read()
  b=input('Which record to update?: ')
  x=int(b)
  x=x-1
  n=input('name to add: ')
  names[x]=n
  p=input('phone number to add: ')
  phones[x]=p
  z=input('zip code to add: ')
  zips[x]=z

def sort():
  read()
  for x in range(len(names)):
    for y in range(len(names)-1):
      if names[y]>names[y+1]:
       t=names[y]
       names[y]=names[y+1]
       names[y+1]=t
       t=zips[y]
       zips[y]=zips[y+1]
       zips[y+1]=t
       t=phones[y]
       phones[y]=phones[y+1]
       phones[y+1]=t
      print(names)

def output_records():
  global names, zips, phones
  f = open("file.txt", "w")
  for x in range(0,len(names)):
    out = names[x] + "," + zips[x] + "," + phones[x] + "\n"
    f.write(out)
  f.close()

def input_records():
  global names, zips, phones
  f = open("file.txt", "r")
  all = f.readlines()
  for record in all:
    tlist = record.split(",")
    names.append(tlist[0])
    zips.append(tlist[1])
    t = tlist[2].strip()
    phones.append(t)
    f.close()


while True:
  cmd=input('command: ')
  if cmd=='add':
    add()
  if cmd=='print':
    read()
  if cmd=='delete':
    delete()
  if cmd=='update':
    update()
  if cmd=='sort':
    sort()
  if cmd=='quit':
    exit()
  output_records()
  input_records()