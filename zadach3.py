def  split_camel_case(s):
    return ''.join ([' ' + c if c.isupper and i !=0 else c for i, c in enumerate(s)])
