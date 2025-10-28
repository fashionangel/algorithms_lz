import random
#создаем наш лист с соткой случайных элементов,котрые мы будем сортировать
list = random.sample (range(0, 1_000_000),100)
#добавляем те же значения листа во второй лист чтобы не переписывать его второй раз
list_1 = list
k = 0
m = 0
#длина листа
n = len(list)
#задаем баблсорт
for i in range (n - 1):
    #задаем элемент который больше i
    for j in range(0, n - i - 1 ):
        if list [j] < list [j + 1]:
            list[j], list[j + 1] = list[j + 1], list[j]
            #добавляем счетчик            
            k += 1 
            print("\n",list,k)


#задаем выборку
for i in range (n):
    #создаем минимальный элемент
    min = i  
    for j in range (i + 1, n):
        if list_1[j] > list_1[i]:
            min = j
    list_1[i], list_1[min] = list_1[min], list_1[i]
    #добавляем счетчик 2
    m += 1
    print("\n",list_1,m)
    
print("Количество сравнений в бабле",k)
print("Количество сравнений в выборке",m)