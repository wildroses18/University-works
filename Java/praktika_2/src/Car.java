public class Car
{
    private String model, license, color;
    private int year;

    public Car(String model,String license,String color,int year)
    {
        this.model = model;
        this.license=license;
        this.color=color;
        this.year=year;
    }

    public Car()
    {}

    public Car(String model,String license)
    {
        this.model = model;
        this.license=license;
    }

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

    public int getCarAge(int year)
    {
        final int YEAR = 2024;
        return YEAR-year;
    }

    public String To_String()
    {
        return "Car " + model + "\n" + license + "\n" + color + "\n" + year + "\n";
    }
}
