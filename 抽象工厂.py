#抽象产品A
class Phone:
    def call(self):
        pass

#具体产品A1
class iPhone(Phone):
    def call(self):
        print("📱 iPhone 打电话")

#具体产品A2
class Huawei(Phone):
    def call(self):
        print("📱 华为手机 打电话")

#新增具体产品
class Xiaomi(Phone):
    def  call(self):
        print("📱 小米手机 打电话")


#抽象产品B
class Charger:
    def charge(self):
        pass

#具体产品B1
class AppleCharger(Charger):
    def charge(self):
        print("🔌 Apple 充电器充电")

#具体产品B2
class TypecCharger(Charger):
    def charge(self):
        print("🔌 Type-C充电器充电")

#新增抽象产品C
class Systems:
    def system(self):
        pass

#具体产品C1
class AppleSystem(Systems):
    def system(self):
        print("装载 Apple操作系统")

#具体产品C2
class HongmengSystem(Systems):
    def system(self):
        print("装载 鸿蒙系统")

#具体产品C3
class AndroidSystem(Systems):
    def system(self):
        print("装载 安卓系统")

#抽象工厂
class AbstractDeviceFactory:
    def create_phone(self):
        pass
    def create_charger(self):
        pass
    def create_system(self):
        pass

#具体工厂1
class AppleFactory(AbstractDeviceFactory):
    def create_phone(self):
        return iPhone()
    def create_charger(self):
        return AppleCharger()
    def create_system(self):
        return AppleSystem()

#具体工厂2
class HuaweiFactory(AbstractDeviceFactory):
    def create_phone(self):
        return Huawei()
    def create_charger(self):
        return TypecCharger()
    def create_system(self):
        return HongmengSystem()

#新增具体工厂
class XiaomiFactory(AbstractDeviceFactory):
    def create_phone(self):
        return Xiaomi()
    def create_charger(self):
        return TypecCharger()
    def create_system(self):
        return AndroidSystem()

#客户端
def client_code(factory: AbstractDeviceFactory):
    phone = factory.create_phone()
    charger = factory.create_charger()
    system = factory.create_system()

    phone.call()
    charger.charge()
    system.system()


if __name__ == "__main__":
    print("===== 购买苹果套装 =====")
    client_code(AppleFactory())

    print("\n===== 购买华为套装 =====")
    client_code(HuaweiFactory())

    print("\n===== 购买小米套装 =====")
    client_code(XiaomiFactory())



