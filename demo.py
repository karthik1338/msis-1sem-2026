import os
os.chdir(r'C:\Users\veena\Desktop\manipal')
path = os.getcwd()
list = ''
for parent , sub, files in os.walk(path):
    # print(parent,sub,files,sep='\n')
    for i in files:
        if ".csv" in i:
            list+=i+'\n'
    # break

print(list)
with open(r"C:\Users\veena\Desktop\manipal\.gitignore",'w') as f:
    f.write(list)
