class VirtualMachine:
    def __init__(self, id, name, cpu, memory, storage):
        self.id = id
        self.name = name

        self.total_cpu = cpu
        self.total_memory = memory
        self.total_storage = storage

        self.available_cpu = cpu
        self.available_memory = memory
        self.available_storage = storage

        self.apps = []

    def run_app(self, app, cpu, memory, storage):
        if cpu <= self.available_cpu and memory <= self.available_memory and storage <= self.available_storage:
            self.apps.append((app, cpu, memory, storage))
            self.available_cpu -= cpu
            self.available_memory -= memory
            self.available_storage -= storage
            print(f"Running {app} on {self.name}")
        else:
            print(f"Not enough resources to run {app} on {self.name}")

    def stop_app(self, app):
        for a in self.apps:
            if a[0] == app:
                self.apps.remove(a)
                self.available_cpu += a[1]
                self.available_memory += a[2]
                self.available_storage += a[3]
                print(f"Stopped {app} on {self.name}. Freed up CPU: {a[1]}, Memory: {a[2]}, Storage: {a[3]}")
                return

    def show_specs(self):
        print(f"VM Name: {self.name}, CPU: {self.available_cpu}/{self.total_cpu}, "
              f"Memory: {self.available_memory}/{self.total_memory}, "
              f"Storage: {self.available_storage}/{self.total_storage}")


class Hypervisor:
    def __init__(self, id, name):
        self.id = id
        self.name = name
        self.vms = []

    def create_vm(self, vm):
        self.vms.append(vm)
        print(f"Created VM {vm.name} on {self.name}")

    def remove_vm(self, vm):
        self.vms.remove(vm)

    def list_vms(self):
        for vm in self.vms:
            print(f"VM ID: {vm.id}, VM Name: {vm.name}")


# TASK 3

hypervisor = Hypervisor(1, "Hypervisor1")

vm1 = VirtualMachine(1, "VM1", 2, 8, 500)
vm2 = VirtualMachine(2, "VM2", 4, 16, 1000)

hypervisor.create_vm(vm1)
hypervisor.create_vm(vm2)

hypervisor.list_vms()

vm1.show_specs()
vm2.show_specs()

vm1.run_app("App1", 1, 2, 125)
vm2.run_app("App2", 1, 12, 750)

vm1.stop_app("App1")
vm2.stop_app("App2")

vm1.show_specs()
vm2.show_specs()


# TASK 4

def calculate_utilization(vm, cpu_used, mem_used, storage_used):
    cpu_percent = (cpu_used / vm.total_cpu) * 100
    mem_percent = (mem_used / vm.total_memory) * 100
    storage_percent = (storage_used / vm.total_storage) * 100

    print(f"Resource utilization for {vm.name} - CPU: {cpu_percent}%, Memory: {mem_percent}%, Storage: {storage_percent}%")


calculate_utilization(vm1, 1, 2, 125)
calculate_utilization(vm2, 1, 12, 750)