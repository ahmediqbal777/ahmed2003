rows =5 
for i in range(1, rows +1 ):
    line=''
    for j in range(1, rows + i):
        if j<=rows-i:
            line+=' '
        else:
            if(j - (rows - i )) % 2==1:
                line+='*'
            else:
                line +=' '
    print(line)