package main.Calculator;

public class TetrationOperation {
    public double tetration(double a, double b) {
        if (b == 0) {
            return 1;
        }
        double result = a;
        for (int i = 1; i < b; i++) {
            result = Math.pow(a, result);
        }
        return result;
    }
}