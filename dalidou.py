from numpy import array
from pickle import *
from random import randint
e=dict(neq=str(),nbp=int(),rang=int())
T=array([int()]*20)
T1=array([e]*20)


def remplirF2():
    global n
    F2=open("resultat.dat","wb")
    FT=open("nombre.txt","r")
    ch=FT.readline().rstrip()
    n=1
    i=0
    
    while (ch!=""):
        e={}
        e["neq"]=ch[0:ch.find("#")]
        e["nbp"]=int(ch[ch.find("#")+1:])
        e["rang"]=n
        T1[i]=e
        i=i+1
        n=n+1
        ch=FT.readline().rstrip()
    b=False
    while b==False :
        b=True
        for i in range (n-1):
            if T1[i]["nbp"]<T1[i+1]["nbp"]:
                b=False
                aux=T1[i]["rang"]
                T1[i]["rang"]=T1[i+1]["rang"]
                T1[i+1]["rang"]=aux
    
    for i in range (n):
        e=T1[i]
        dump(e,F2)
    F2.close()
    FT.close()

def remplir():
    for i in range(n):
        T[i] = randint(0, n-1)
        while (T[i] == i or distinct(T[i],i)==False):
            T[i] = randint(0, n-1)
            
def distinct(x,j):
    if j==0:
        b= True
    else:
        b=True
        i=0
        while (b==True and i<j):
            if T[i] == x:
                b=False
            i=i+1
    return b

        
    
    
    
    
def remplirF():
    F=open("prochainsMatchs.txt","w")
    for i in range (n):
        eq1=T1[i]["neq"]
        eq2=T1[T[i]]["neq"]
        ch=eq1+eq2
        F.write(ch+"\n")
    F.close()
    

    
    
#pp
remplirF2()
remplir()
remplirF()
        
    
        
    
        