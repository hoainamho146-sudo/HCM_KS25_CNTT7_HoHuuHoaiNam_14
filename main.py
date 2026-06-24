from abc import ABC, abstractmethod

class BaseVehicle(ABC):
    def __init__(self):
        self.__odometer = 0.0
    @property
    def odometer(self):
        return self.__odometer
    @abstractmethod
    def calculate_effiency(self):
        pass
    def drive(self, distance):
        if distance > 0:
            self.__odometer += distance
        else: 
            raise ValueError("Số km di chuyển phải lớn hơn 0")
    def __lt__(self, other):
        if not isinstance(other, BaseVehicle):
            return NotImplemented
        return self.odometer < other.odometer
    @staticmethod
    def validate_license_plate(plate):
        if len(plate) == 9 and plate.startswith("29"):
            return True
        return False

class AutonomousFeature:
    def calculate_effiency(self):
        return 95.0
    
class ElectricBus(BaseVehicle):
    def calculate_effiency(self):
        effiency = 100 - (self.odometer * 0.005)
        return max(effiency, 50.0)
    
class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_effiency(self):
        ebus_effiency = ElectricBus.calculate_effiency(self)
        auto_effiency = AutonomousFeature.calculate_effiency(self)
        return (ebus_effiency + auto_effiency) / 2

def main():
    current_vehicle = None
    while True:
        print("=== SMART TRANSIT MENU ===")
        print("1. Khởi tạo & Đăng ký xe lái RoboBus mới")
        print("2. Giả lập vận hành & Kiểm tra hiệu suất")
        print("3. Thoát")
        choice = input("Chọn chức năng (1-3): ")

        match choice:
            case '1':
                while True:
                    plate = input("Nhập biển số xe (9 ký tự, bắt đầu bằng 29): ")
                    if RoboBus.validate_license_plate(plate):
                        current_vehicle = RoboBus()
                        print("[Thành công]: Khởi tạo phương tiện RoboBus thành công!")
                        print("[MRO Architecture]: ")
                        for idx, cls in enumerate(RoboBus.__mro__):
                            print(f"{idx + 1}. {cls.__name__}")
                        break
                    else:
                        print("Biển số không hợp lệ. Phải có đúng 9 ký tự và bắt đầu bằng '29'. Vui lòng nhập lại.")                     
            case '2':
                pass
            case '3':
                print("Thoát chương trình")
                break
            case _:
                print("Lựa chọn không hợp lệ")
                return
main()   