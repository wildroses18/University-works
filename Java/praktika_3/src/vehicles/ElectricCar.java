package vehicles;

public class ElectricCar extends Car{
    private String batteryCapacity;

    public ElectricCar()
    {
        setEngineType("Electric");
    }

    public void setBatteryCapacity(String batteryCapacity)
    {
        this.batteryCapacity=batteryCapacity;
    }

    public String getBatteryCapacity()
    {
        return batteryCapacity;
    }
}
