package vehicles;

public abstract class Vehicle {
    private String model, license, color, ownerName, insuranceNumber;
    private int year;
    protected String engineType;

    public Vehicle (String model,String license,String color,String ownerName,String insuranceNumber, int year, String engineType)
    {
        this.model = model;
        this.license=license;
        this.color=color;
        this.year=year;
        this.ownerName=ownerName;
        this.insuranceNumber=insuranceNumber;
        this.engineType=engineType;
    }

    public Vehicle (String model,String license,String color,String ownerName,String insuranceNumber, int year)
    {
        this.model = model;
        this.license=license;
        this.color=color;
        this.year=year;
        this.ownerName=ownerName;
        this.insuranceNumber=insuranceNumber;
    }

    public abstract String vehicleType();

    public void setLicense(String license)
    {
        this.license=license;
    }

    public String getLicense()
    {
        return license;
    }

    public void setModel(String model)
    {
        this.model=model;
    }

    public String getModel()
    {
        return model;
    }

    public void setColor(String color)
    {
        this.color=color;
    }

    public String getColor()
    {
        return color;
    }

    public void setYear(int year)
    {
        this.year=year;
    }

    public int getYear()
    {
        return year;
    }

    public void setOwnerName (String ownerName) {this.ownerName=ownerName;}

    public void setInsuranceNumber(String insuranceNumber) {this.insuranceNumber=insuranceNumber;}

    public void setEngineType(String engineType) {this.engineType=engineType;}

    public String getOwnerName() {return ownerName;}

    public String getInsuranceNumber() {return insuranceNumber;}

    public String getEngineType() {return engineType;}

    public String To_String()
    {
        return vehicleType() + "\n" + model + "\n" + license + "\n" + color + "\n" + year + "\n" + ownerName + "\n" + insuranceNumber + "\n" + engineType;
    }
}
