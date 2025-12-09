
def printFile(path):
    print('\n'+path+': ')
    f = open(path, 'r', encoding='utf-8')
    line = f.readline()
    i = 0
    while line:
        print(' '+str(i)+'.'+line.strip())
        line = f.readline()
        i +=1
    f.close()

if __name__ == "__main__":
    printFile('trucks/data_tr.txt')
    printFile('buses/data_bus.txt')
    printFile('cars/data_car.txt')
    input("Press Enter to exit...")
