#задаем элементы для счетчика
k = 0
m = 0 
#прописываем тру фолз для нахождения элементов из списка
if_is = True
if_is1 = True
#задаем сам лист
lis = list(range(1, 101))
#искомое число(которое мы хотим найти)
isk = 99
index = 0
#прописываем линейный поиск
for i in range (0, len(lis)):
    if lis[i] == isk:
        index = i
        if_is = False
        break
    #счетчик
    k +=1
#проверяем есть ли он в списке
if if_is == False:
    print(index,k)
else:
    print('Элемент не найден ')
#Бинарный поиск
#хадаем первый элемент
first = 0
#вычисляем последний
last = len(lis) - 1 
index_1 = -1
#создаем цикл
while(first <= last) and (index_1 == - 1):
    # находим середину от которой и пойдет поиск
    mid = int((first+last)//2)
    if lis[mid] == isk:
        index_1 = mid
        if_is1 = False
        break
    #условия для находжения нашего эелемента от середины,опираясь на нее
    else:
        if isk < lis[mid]:
            last = mid - 1
        else:
            first = mid + 1
    m += 1
        
if if_is1 == False:
    print(index_1,m)
else:
    print('Элемент не найден ')