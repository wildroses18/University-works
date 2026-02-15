public class Converter {
    private String result;

    public Converter(String number_s) throws Exception
    {
        for (char c : number_s.toCharArray()) {
            if (((int) c < 48 || (int) c > 59)) {
                throw new Exception("Число должно содержать только цифры");
            }
        }
        int number = Integer.parseInt(number_s);
        if (number<100 || number>999)
        {
            throw new Exception ("Число должно быть трехзначным");
        }

        String [] units = {"", "один", "два", "три", "четыре", "пять", "шесть", "семь", "восемь", "девять"};
        String [] hundreds = {"", "сто", "двести", "триста", "четыреста"};
        String [] teens = {"десять", "одиннадцать", "двенадцать", "тринадцать", "четырнадцать", "пятнадцать", "шестнадцать", "семнадцать", "восемнадцать", "девятнадцать"};
        String [] tens = {"", "", "двадцать", "тридцать", "сорок", "пятьдесят", "шестьдесят", "семьдесят", "восемьдесят", "девяносто"};
        String result;

        int hunds = number/100;
        int remainder = number%100;

        if (hunds >= 5)
            result = units[hunds]+"сот ";
        else
            result = hundreds[hunds] + " ";

        if (remainder >= 10 && remainder < 20)
            result += teens[remainder-10] + " ";
        else
        {
            int ten = remainder/10;
            int unit = remainder%10;

            if (ten > 0)
                result += tens[ten] + " ";
            result += units[unit];
        }

        this.result=result;
    }

    public String getResult()
    {
        return result;
    }
}
