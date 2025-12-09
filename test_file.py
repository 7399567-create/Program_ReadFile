<<<<<<< HEAD




=======
>>>>>>> 87746ba (add reading car file)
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
<<<<<<< HEAD
    printFile('buses/data_bus.txt')
    input("Press Enter to exit...")
=======
    printFile('cars/data_car.txt')
    input("Press Enter to exit...")
>>>>>>> 87746ba (add reading car file)
