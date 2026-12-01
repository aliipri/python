class Device:
    discount = 0

    def __init__(self, name, brand, price, count=1):
        self.name = name
        self.brand = brand
        self.price = price
        self.count = count

    def final_price(self):
        return self.price * (100 - Device.discount) // 100

    def __str__(self):
        return (
            self.name + " " + self.brand +
            " — " + str(self.final_price()) +
            " руб., " + str(self.count) + " шт."
        )


class Store:
    def __init__(self, name):
        self.name = name
        self.devices = []

    def add(self, device):
        self.devices.append(device)

    def find(self, name):
        for device in self.devices:
            if device.name == name:
                return device

        return None

    def sell(self, name, count=1):
        device = self.find(name)

        if device is None:
            raise ValueError(
                "товара «" + name + "» нет в магазине"
            )

        if device.count < count:
            raise ValueError(
                "«" + name + "»: в наличии только " +
                str(device.count) + " шт."
            )

        device.count = device.count - count

        summa = device.final_price() * count

        return summa

    def in_stock(self):
        result = []

        for device in self.devices:
            if device.count > 0:
                result.append(device)

        return result

    def transfer(self, name, other):
        device = self.find(name)

        if device is None:
            raise ValueError(
                "товара «" + name + "» нет в магазине"
            )

        self.devices.remove(device)
        other.add(device)

    def __str__(self):
        return self.name + ": товаров " + str(len(self.devices))


store = Store("ТехноМир")

store.add(Device("Смартфон", "Samsung", 30000, 5))
store.add(Device("Ноутбук", "Lenovo", 65000, 2))
store.add(Device("Наушники", "Sony", 8000, 10))
store.add(Device("Телевизор", "LG", 45000, 3))
store.add(Device("Планшет", "Apple", 55000))


print(store)

print()
print("Товары по цене:")

by_price = sorted(
    store.devices,
    key=lambda device: device.final_price()
)

for device in by_price:
    print(" ", device)


print()
print("Товары по бренду:")

by_brand = sorted(
    store.devices,
    key=lambda device: device.brand
)

for device in by_brand:
    print(" ", device)


print()

summa = store.sell("Наушники", 3)
print("Продали наушники, к оплате:", summa, "руб.")

summa = store.sell("Планшет")
print("Продали планшет, к оплате:", summa, "руб.")


print()

try:
    store.sell("Планшет")
except ValueError as error:
    print("Ошибка:", error)

try:
    store.sell("Фотоаппарат")
except ValueError as error:
    print("Ошибка:", error)


print()
print("В наличии:")

devices = store.in_stock()

devices = sorted(
    devices,
    key=lambda device: device.name
)

for device in devices:
    print(" ", device)


print()
print("Чёрная пятница, скидка 20%")

Device.discount = 20

summa = store.sell("Смартфон", 2)

print("Продали два смартфона, к оплате:", summa, "руб.")


print()

branch = Store("ТехноМир на Ленина")

store.transfer("Телевизор", branch)

print(store)
print(branch)

for device in branch.devices:
    print(" ", device)