public class Main {
    public static void main(String[] args)
    {
        Car Audi = new Car("Audi A7","M484TH","black",2023);
        Car car = new Car();
        Car Porsche = new Car("Porsche Panamera", "T456EP");

        System.out.println(Audi.To_String());
        System.out.println(car.To_String());
        System.out.println(Porsche.To_String());

        car.setModel("Lada Granta");
        car.setLicense("H376AB");
        car.setColor("pink");
        car.setYear(2015);

        System.out.println(car.getModel());
        System.out.println(car.getLicense());
        System.out.println(car.getColor());
        System.out.println(car.getYear());
        System.out.println(car.getCarAge(car.getYear()));
    }
}
