

f = open('trucks/data_tr.txt', 'r', encoding='utf-8')

line = f.readline()
while line:
    print(' '+line.strip())
    line = f.readline()

f.close()
input()
