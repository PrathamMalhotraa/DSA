def encode(strs):
    if strs== [""]:
        return '-'
    if len(strs) ==0:
        return ''
    encode = ''
    for i in range(len(strs)):
        if i==0:
            encode = encode+strs[i]
        else:
            encode = encode+ '---'+ strs[i]

    return (encode)

def decode(s: str):
    if s == '-':
        return ['']
    if s == '':
        return []
    count_hyphen =0
    single_string = ''
    output = []
    counter = 0
    for item in s:
        print(item)
        if item != '-':
            if counter != len(s)-1:
                single_string = single_string + item
            elif counter == len(s)-1:
                single_string = single_string + item
                output.append(single_string)
        elif item == '-':
            if count_hyphen<3:
                count_hyphen =count_hyphen+1
            
            if count_hyphen==3:
                #we found our string
                output.append(single_string)
                single_string = ''
                count_hyphen =0
        counter+=1
    return(output)  
        # count_hyphen =0


out = encode([""])
print(out)
print(decode(out))