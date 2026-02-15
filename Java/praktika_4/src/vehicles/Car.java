package vehicles;

public class Car extends Vehicle{
    public Car(String model,String license,String color,String ownerName,String insuranceNumber, int year,String engineType)
    {
        super(model, license, color, ownerName, insuranceNumber, year, engineType);
    }

    @Override
    public String vehicleType()
    {
        return "Car";
    }
}
