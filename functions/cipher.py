# { "text": string, "offset": int, "mode": "encrypt"/”decrypt” }










def get_letter(letter,offset):
    alfb = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    l_index = (alfb.index(letter)- offset )
    if l_index > 25:
        return alfb[l_index % 25]
    else: return alfb[l_index]


def get_crypt_letter(letter,offset):
    alfb = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    l_index = (alfb.index(letter)+ offset )
    if l_index > 25:
        return alfb[l_index % 25]
    else: return alfb[l_index]

def cheaser_crypt(str: str,offset,mode):
    the_mode= {'decrypt':get_letter, 'encrypt':get_crypt_letter}
    new_str = ''
    str = str.lower()
    for i in str:
        new_str += the_mode[mode](i,offset)
    return {"encrypted_text": new_str}
    

