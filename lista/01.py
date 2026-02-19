import array

class MyArrayList:
    def __init__(self,s):
        self.items = array.array('i',[0 for i in range (s)])#s eh tamanho da lista, add 0 em cada elemento
        self.count = 0
        #self.count - armazena a posição do ultimo no final da lista

    def AddLast(self, newItem):
        if (self.IsFull()):
            raise Exception('lista cheia')

        #insere no final da fila
        self.items[self.count] = newItem
        self.count += 1

    def AddFirst(self, newItem):
        if (self.IsFull()):
            raise Exception('lista cheia')

        #empurra todos os items pra uma casa pra frente
        for i in range (self.count,0,-1):
            self.items[i] = self.items[i-1]

        #insere o item no inicio da lista
        self.items[0] = newItem
        self.count += 1

    #def InsertAt(self, i , newItem):

    def RemoveLast(self):
        if (self.IsEmpty()):
            raise Exception('lista vazia')

        #decrementar o count eh suficiente para remover o ultimo item da lista
        #ja que ele some
        self.count -= 1

    def RemoveFirst(self):
        if (self.IsEmpty()):
            raise Exception('lista vazia')

        for i in range(0, self.count-1):
            self.items[i] = self.items [i + 1]

        self.count -= 1

    def Remove(self,item):
        #busca pelo item a ser removido
        k = 0
        while (k < self.count and self.items[k] != item):
            k += 1

        #k sera menor que self.count caso
        # o item seja encontrado. Nesse caso, k
        # será a posição do item a ser removido
        if k < self.count:
            for i in range(k, self.count-1):
                self.items[i] = self.items [i + 1]
            self.count -= 1
            return True

        return False

    def RemoveAt(self,i):

    def Find(self,item):


    def Get (self, i):
        if (i >= self.count):
            raise Exception('Pos. inválida')

        #retorna o i-ésimo item da lista
        return self.items[i]

    def Set (self, i , newItem):
        if (i >= self.count):
            raise Exception('Pos. inválida')

        #atualiza o i-ésimo item da lista
        self.items[i] = newItem

    def IsFull(self):
        return self.count == len(self.items)

    def IsEmpty(self):
        return (self.count == 0)

    def Count(self):
        return len(self.count)


l1 = MyArrayList(2)
l1.AddFirst(4)
l1.AddFirst(5)
print(l1.Get(1))