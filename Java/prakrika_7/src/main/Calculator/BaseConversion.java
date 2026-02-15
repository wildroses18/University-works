package main.Calculator;

public class BaseConversion {
    public String toBinary(int number) {
        return Integer.toBinaryString(number);
    }

    public String toHexadecimal(int number) {
        return Integer.toHexString(number);
    }
}