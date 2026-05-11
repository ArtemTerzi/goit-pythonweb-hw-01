from abc import abstractmethod, ABC
import logging

logging.basicConfig(format="%(asctime)s %(message)s", level=logging.INFO)


class Vehicle(ABC):
    def __init__(self, make: str, model: str) -> None:
        self.make = make
        self.model = model

    @abstractmethod
    def start_engine(self):
        pass


class Car(Vehicle):
    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Двигун запущено")


class Motorcycle(Vehicle):
    def start_engine(self) -> None:
        logging.info(f"{self.make} {self.model}: Мотор заведено")


class VehicleFactory(ABC):
    @abstractmethod
    def create_car(self) -> Car:
        pass

    @abstractmethod
    def create_motorcycle(self) -> Motorcycle:
        pass


class USVehicleFactory(VehicleFactory):
    _spec = "(US Spec)"

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} {self._spec}")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} {self._spec}")


class EUVehicleFactory(VehicleFactory):
    _spec = "(EU Spec)"

    def create_car(self, make: str, model: str) -> Car:
        return Car(make, f"{model} {self._spec}")

    def create_motorcycle(self, make: str, model: str) -> Motorcycle:
        return Motorcycle(make, f"{model} {self._spec}")


def main() -> None:
    eu_factory: VehicleFactory = EUVehicleFactory()
    us_factory: VehicleFactory = USVehicleFactory()

    vehicle1: Vehicle = eu_factory.create_car("Toyota", "Corolla")
    vehicle1.start_engine()

    vehicle2: Vehicle = eu_factory.create_motorcycle("Harley-Davidson", "Sportster")
    vehicle2.start_engine()

    vehicle3: Vehicle = us_factory.create_car("Toyota", "Corolla")
    vehicle3.start_engine()

    vehicle4: Vehicle = us_factory.create_motorcycle("Harley-Davidson", "Sportster")
    vehicle4.start_engine()


if __name__ == "__main__":
    main()
