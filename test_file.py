
def printFile(path):
    print('\n'+path+': ')
    f = open(path, 'r', encoding='utf-8')
    line = f.readline()
    while line:
        print(' '+line.strip())
        line = f.readline()
    f.close()

if __name__ == "__main__":
    printFile('trucks/data_tr.txt')
    printFile('buses/data_bus.txt')
    printFile('cars/data_car.txt')
    input("Press Enter to exit...")
