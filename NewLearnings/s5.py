''' ''.join() in Python is used to join 
      elements of a list (or any iterable) into a single string, 
      with the string ' ' (a space in this case) placed between each element.'''
name_list = ['d', 'e', 'v']
k = ''.join(name_list)
print(k)


# use :

def to_spongecase(text):
    new_text = []
    let_count = 0
    for ch in text:
        if ch.isalpha():
            if let_count % 2 == 0:
                new_text.append(ch.lower())
            else:
                new_text.append(ch.upper())
            let_count += 1
        else:
            new_text.append(ch)
    return str(''.join(new_text))
