import java.util.Scanner;

public class Main {
    public static String Ending(int value)
    {
        int digit=value%10;
        if ((value>=10 && value<=20) || digit>5 || digit==0)
        {
            return "ей";
        }
        else if (digit==1)
        {
            return "ь";
        }
        else
        {
            return "я";
        }
    }

    public static void main(String[] args)
    {
        final double ROUBLES_PER_YUAN = 11.91;

        int yuan, digit;
        double roubles;

        Scanner input = new Scanner(System.in);

        System.out.print("Введите сумму денег в юанях: ");
        yuan = input.nextInt();

        digit=yuan%10;

        roubles = ROUBLES_PER_YUAN * yuan;
        System.out.println(yuan + " юан" + Ending(yuan) + " = " + Math.round(roubles) + " рубл" + Ending((int)roubles));
    }
}