def fence_crypt(txt):
    
    front = ''
    back = ''
    for i in range(len(txt)):
        if i % 2:
            back += txt[i]
        else:  front += txt[i]


    return {"encrypted_text": front+back}


def fence_decrypt(txt):
    if len(txt)%2:
        front = txt[:len(txt)//2+1]
        back = txt[len(txt)//2+1:]
        
    else:
        front = txt[:len(txt)//2]
        back = txt[len(txt)//2:]
            
    print(front,back)
    new_str = ''
    for i in range(len(txt)//2):
        new_str += front[i]+back[i]
    if len(front) > len(back):
        new_str += front[len(front)-1]
    return {"encrypted_text": new_str} 