import java.util.Scanner;

public class Main {
    public static void main(String[] args) {
        Scanner scanner = new Scanner(System.in);
        System.out.println("Введите трехзначное число: ");
        String number_s = scanner.nextLine();

        try {
            Converter converter = new Converter(number_s);
            System.out.println(converter.getResult());
        } catch (Exception e){
            System.out.println(e.getMessage());
        }

    }
}
