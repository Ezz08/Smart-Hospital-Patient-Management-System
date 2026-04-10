class Patient:
    def __init__(self,name,age):
        self.name = name
        self.age = age

    def get_priority(self):
        return 0
    

    def treat(self):
        print(f"Treating patient: {self.name}, Age: {self.age}")

class EmergencyPatient(Patient):
    def get_priority(self):
        return 10
    
    def treat(self):
        print(f"Treating emergency patient: {self.name}, Age: {self.age}")

class NormalPatient(Patient):
    def get_priority(self):
        return 1
    
    def treat(self):
        print(f"Treating normal patient: {self.name}, Age: {self.age}")

class Stack:
    def __init__(self,max_size = 5):
        self.items = []
        self.top = -1
        self.MAX_SIZE = max_size

    def push(self, item):
        if self.is_full():
            print("Stack overflow! Cannot push item.")
        else:
            self.top += 1
            self.items.append(item)
            print(f"Pushed {item.name} onto stack.")

    def pop(self):
        if self.is_empty():
            print("Stack underflow! Cannot pop item.")
            return -1
        item = self.items.pop()    
        self.top -= 1
        return item

    def is_full(self):
        return self.top == self.MAX_SIZE - 1

    def is_empty(self):
        return self.top == -1   

class Queue:
    def __init__(self,max_size = 5):
        self.items= []
        self.front = 0
        self.rear = -1
        self.MAX_SIZE = max_size
    
    def enqueue(self, item):
        if self.is_full():
            print("Queue overflow! Cannot enqueue item.")
        else:
            self.rear += 1
            self.items.append(item)
            print(f"Enqueued {item.name} to queue.")    

    def dequeue(self):  
        if self.is_empty():
            print("Queue underflow! Cannot dequeue item.")
            return -1
        else:
            item = self.items.pop(0)
            self.rear -= 1
            return item        

    def is_full(self):
        return len(self.items) == self.MAX_SIZE
    
    def is_empty(self):
        return len(self.items) == 0

class Hospital:
    def __init__(self):
        self.emergency_stack = Stack()
        self.normal_queue = Queue()     

    def add_patient(self,patient):
        if isinstance(patient, EmergencyPatient):
            self.emergency_stack.push(patient)
        elif isinstance(patient, NormalPatient):
            self.normal_queue.enqueue(patient)
        else:
            print("Unknown patient type!")
            return None

    def get_next_patient(self):
        if not self.emergency_stack.is_empty():
            return self.emergency_stack.pop()
        elif not self.normal_queue.is_empty():
            return self.normal_queue.dequeue()
        else:
            print("No patients waiting!")
            return None        
    def treat_next_patient(self):
        patient = self.get_next_patient()
        if patient != None:
            patient.treat()

    def _len__(self):
        return len(self.emergency_stack.items) + len(self.normal_queue.items)

# Usage Example
hospital = Hospital()

e1 = EmergencyPatient("Alice", 55)
e2 = EmergencyPatient("Bob", 70)
n1 = NormalPatient("Charlie", 30)
n2 = NormalPatient("David", 25)

hospital.add_patient(e1)
hospital.add_patient(n1)
hospital.add_patient(e2)
hospital.add_patient(n2)

print("=== Patient Priorities ===")
for p in hospital.emergency_stack.items:
    print(f"{p.name}: Priority {p.get_priority()}")

for p in hospital.normal_queue.items:
    print(f"{p.name}: Priority {p.get_priority()}")


print("\n=== All patients after adding ===")
hospital.emergency_stack.items
hospital.normal_queue.items

print("\n--- Emergency Stack ---")
for p in reversed(hospital.emergency_stack.items):
    print(f"{p.name} (Emergency)")

print("\n--- Normal Queue ---")
for p in hospital.normal_queue.items:
    print(f"{p.name} (Normal)")

print("\n=== Treating patients ===")
hospital.treat_next_patient()
hospital.treat_next_patient()
hospital.treat_next_patient()
hospital.treat_next_patient()
hospital.treat_next_patient()


print("\nNumber of patients remaining in hospital:", len(hospital.emergency_stack.items) + len(hospital.normal_queue.items))                