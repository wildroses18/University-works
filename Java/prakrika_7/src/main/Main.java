package main;

import main.Calculator.Calculator;

public class Main {
    public static void main(String[] args) {
        Calculator calculator = new Calculator();

        // Примеры использования
        System.out.println("Addition: " + calculator.add(5, 3));
        System.out.println("Subtraction: " + calculator.subtract(5, 3));
        System.out.println("Multiplication: " + calculator.multiply(5, 3));
        System.out.println("Division: " + calculator.divide(5, 3));
        System.out.println("Power: " + calculator.power(2, 3));
        System.out.println("Binary of 10: " + calculator.toBinary(10));
        System.out.println("Hexadecimal of 255: " + calculator.toHexadecimal(255));
        System.out.println("Tetration of 2^3: " + calculator.tetration(2, 3));
    }
}