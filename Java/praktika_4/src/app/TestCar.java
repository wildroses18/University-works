package app;

import vehicles.Car;
import vehicles.ElectricCar;

public class TestCar {
    public static void main(String[] args) {
        Car car = new Car("Audi", "M484TH76", "black", "Leha", "89898989", 2023, "Gas");
        ElectricCar electricCar = new ElectricCar("Tesla", "X359XO77", "grey", "Bogdan", "161161", 2022, "220kVh", "Gas");

        car.setModel("Lada Granta");
        car.setLicense("H376AB");
        car.setColor("pink");
        car.setYear(2015);
        car.setInsuranceNumber("1232514");
        electricCar.setInsuranceNumber("9432349134");

        car.setOwnerName("Dima");
        electricCar.setOwnerName("Misha");

        car.setEngineType("Petrol");

        electricCar.setBatteryCapacity("180 kVh");

        System.out.println(electricCar.To_String());
        System.out.println("\n");
        System.out.println(car.To_String());
    }
}
