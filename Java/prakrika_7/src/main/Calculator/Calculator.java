package main.Calculator;

public class Calculator {
    private BasicOperations basicOperations;
    private PowerOperation powerOperation;
    private BaseConversion baseConversion;
    private TetrationOperation tetrationOperation;

    public Calculator() {
        this.basicOperations = new BasicOperations();
        this.powerOperation = new PowerOperation();
        this.baseConversion = new BaseConversion();
        this.tetrationOperation = new TetrationOperation();
    }

    public double add(double a, double b) {
        return basicOperations.add(a, b);
    }

    public double subtract(double a, double b) {
        return basicOperations.subtract(a, b);
    }

    public double multiply(double a, double b) {
        return basicOperations.multiply(a, b);
    }

    public double divide(double a, double b) {
        return basicOperations.divide(a, b);
    }

    public double power(double base, double exponent) {
        return powerOperation.power(base, exponent);
    }

    public String toBinary(int number) {
        return baseConversion.toBinary(number);
    }

    public String toHexadecimal(int number) {
        return baseConversion.toHexadecimal(number);
    }

    public double tetration(double a, double b) {
        return tetrationOperation.tetration(a, b);
    }
}