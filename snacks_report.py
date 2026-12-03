# -*- coding: utf-8 -*-
"""
Created on Thu Dec  3 19:27:15 2026

@author: User
"""
validrows=[]
sold={}
kinds={}
L=[]
try:
    with open('snacks.txt') as file:
        for line in file:
            line=line.strip()
            if line=='':
                continue
            fields=line.split(',')
            name=fields[0]
            snack=fields[1]
            try:
                amount=int(fields[2])
            except ValueError:
                continue
            validrows.append(line+'\n')
            sold[name]=amount
            if snack not in kinds:
                kinds[snack]=[]
            kinds[snack].append(name)
    print(len(validrows))
    print(f'Sold: {sold}') 
    print(f'Kinds: {kinds}')
    print(len(kinds['chips']))
    for row in validrows:
        fields=row.strip().split(',')
        if int(fields[2])>=3:
            L.append(fields[0]+'\n')
    with open('big.txt','w') as file:
        for item in L:
            file.write(item)
            
except FileNotFoundError:
    print('File not found.')
    
            
            
            
        
            