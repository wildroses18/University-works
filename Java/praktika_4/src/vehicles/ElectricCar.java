package vehicles;

public class ElectricCar extends Car{
    private String batteryCapacity;

    public ElectricCar(String model,String license,String color,String ownerName,String insuranceNumber, int year, String batteryCapacity, String engineType)
    {
        super(model,license,color,ownerName,insuranceNumber,year,engineType="Electric");
        this.batteryCapacity=batteryCapacity;
    }

    public void setBatteryCapacity(String batteryCapacity) {this.batteryCapacity=batteryCapacity;}

    public String getBatteryCapacity() {return batteryCapacity;}

    @Override
    public String vehicleType()
    {
        return "ElectricCar";
    }

    @Override
    public String To_String()
    {
        return vehicleType() + "\n" + getModel() + "\n" + getLicense() + "\n" + getColor() + "\n" + getYear() + "\n" + getOwnerName() + "\n" + getInsuranceNumber() + "\n" + engineType + "\n" + batteryCapacity;
    }
}
