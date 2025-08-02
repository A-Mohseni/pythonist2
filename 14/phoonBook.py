from datetime import datetime

import json
from nt import write
import os
import pickle
import yaml
import csv
contacts=[]
STORAGE="csv"
KEYS='first_name last_name phone_number email'.split()



def log(func):
    def inner(*args):
        date = datetime.now().strftime('%Y-%m-%d')
        time = datetime.now().strftime('%H:%M:%S')
        try:
            message = func(*args)
            message = message if message else '' 
            level = 'INFO'
        except Exception as e:
            message = str(e)
            level = 'ERROR'
        with open('log.txt', 'a') as f:
            f.write(f'{date} {time} {level} <{func.__name__}> {message}\n')
    return inner

@log
def add(): 
    contacts.append(dict(
        first_name=input('first name: '),
        last_name= input('last name: '),
        phone_number=input('phone number: '),
        email=input('Email: '),

    ))
    save()
    return 'the contact has been saved.'
@log
def view(l): 
    KEYS='first_name last_name phone_number email'.split() 
    if l:
        print('#', *[k.upper().center(15) for k in KEYS])
        for idx, contact in enumerate(l, start=1):
            print(str(idx).center(3), *[str(contact[k]).center(15) for k in KEYS], sep='|')
    else:
        print('nothing to show')
@log
def find(view_only=False):
    result=[]
    x=input('who do you look for?')
    for contact in contacts:
        if x in ';'.join(contact.values()):
            result.append(contact)
    
    if result:
        view(result)
        if not view_only:
            if len(result)>1:
                n=int(input('which one??'))
                return result[n-1] 
                return result[n] if 0 <= n < len(result) else None
            elif len(result)==1:
                return result[0]
    else:
        print('No contacts found!')
        return None
@log
def edit(): 
    contact=find()
    if contact:
        idx=contacts.index(contact)
        contacts[idx].update(
            first_name=input(f'first name: ({contact["first_name"]})')or contact["first_name"],
            last_name= input(f'last name: ({contact["last_name"]})')or contact["first_name"],
            phone_Number=input(f'phone number: ({contact["phone_Number"]})')or contact["first_name"],
            email=input(f'Email: ({contact["email"]})')or contact["first_name"],   
        )
       
        message='the contact has been edited'                     
        print( message)
        return message   
    else:
        message='no one edited'
        print( message)
        save()
        return message
@log
def help_(): 
    print("""
=== Phone Book Menu ===
a, add    - Add new contact
v, view   - View all contacts
f, find   - Find contact
d, delete - Delete contact
e, edit   - Edit contact
h, help   - Show this help
x, exit   - Exit program
=====================
""")
@log
def delete(): 
    contact = find()
    if contact:
       if input('are you sure? ').strip().lower().startswith('y'):
           contacts.remove(contact)
           message=(f'{contact["first_name"].capitalize()} {contact["last_name"].capitalize()}  has been deleted!')
           print(message)
           save()
           return message 

    else:
       message='no one to delete'
       print(message)
       return message 
@log
def exit_(): 
    exit()
@log
def save(): 
    match STORAGE:
        case "text":
            with open ('data.txt','w') as f:
                f.write(str(contacts))
        case "json" :
            with open('data.json', 'w') as f:
                json.dump(contacts, f, indent=4)
        case "pickle" :
            with open('data.pkl', 'wb') as f:
                pickle.dump(contacts, f)
        case "yaml" :
            with open('data.yml', 'w') as f:
                yaml.dump(contacts, f)
        case "csv" :
            with open('data.csv', 'w') as f:
                writer= csv.DictWriter(f,fieldnames=KEYS)
                writer.writeheader()
                writer.writerows(contacts)

def load(): 
    global contacts
    try:
        match STORAGE:
            case 'text':
                with open('data.txt','r') as f:
                    contacts=eval(f.read())
            case "json":
                with open('data.json','r') as f:
                    contacts = json.load(f)
            case "pickle":
                with open('data.pkl','rb') as f:
                    contacts = pickle.load(f)  
            case "yaml":
                with open('data.yml','r') as f:
                    contacts = yaml.load(f,loader=yaml.FullLoader)  
            case "csv":
                with open('data.csv','r') as f:
                    reader=csv.DictReader(f)   
                    for row in reader:
                        contacts.append(row)
    except FileNotFoundError:
        print('welcome!')
        help_()
@log       
def menu():
    while True:
        match input('->').strip().lower():
            case 'a'|'add':
                 add()
            case 'v'|'view':
                view(contacts)
            case 'f'|'find':
                find(view_only=True)
            case 'd'|'delete':
                delete()
            case 'e'|'edit':
                edit()
            case 'h'|'help':
                help_()
            case 'x'|'exit'|'quiet'|'!'|'q':
                exit_()
            case _:
                print('wrong command!') 
                help_() 

if __name__== '__main__' :
    load()
    menu()
