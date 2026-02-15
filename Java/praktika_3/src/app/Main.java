package app;

import vehicles.Car;
import vehicles.ElectricCar;

public class Main {
    public static void main(String[] args) {
        Car car = new Car();
        ElectricCar electricCar = new ElectricCar();

        car.setInsuranceNumber("1232514");
        electricCar.setInsuranceNumber("9432349134");

        car.setOwnerName("Dima");
        electricCar.setOwnerName("Misha");

        car.setEngineType("Petrol");

        electricCar.setBatteryCapacity("180 kVh");

        System.out.println(car.getInsuranceNumber());
        System.out.println(car.getOwnerName());
        System.out.println(car.getEngineType());
        System.out.println("\n");
        System.out.println(electricCar.getInsuranceNumber());
        System.out.println(electricCar.getOwnerName());
        System.out.println(electricCar.getEngineType());
        System.out.println(electricCar.getBatteryCapacity());
    }
}