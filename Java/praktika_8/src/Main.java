import Race.CarDriver;
import Race.Timer;

public class Main {
    public static void main(String[] args) {
        // Параметры гонки
        double raceDistance = 1000.0; // Дистанция гонки в метрах

        // Параметры первого автомобилиста
        CarDriver car1 = new CarDriver("Driver 1", 100.0, 20.0, 10.0, 3.0, raceDistance);
        // Параметры второго автомобилиста
        CarDriver car2 = new CarDriver("Driver 2", 120.0, 24.0, 8.0, 4.0, raceDistance);

        // Создаем потоки для каждого автомобилиста
        Thread car1Thread = new Thread(car1);
        Thread car2Thread = new Thread(car2);

        // Запускаем потоки
        car1Thread.start();
        car2Thread.start();

        // Создаем поток для подсчета времени
        Timer timer = new Timer(car1, car2);
        timer.start();
    }
}