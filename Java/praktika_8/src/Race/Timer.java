package Race;

import java.lang.Math;

public class Timer extends Thread {
    private final CarDriver car1;
    private final CarDriver car2;

    public Timer(CarDriver car1, CarDriver car2) {
        this.car1 = car1;
        this.car2 = car2;
    }

    @Override
    public void run() {
        double lastTime = 0.0; // Последнее обновленное время
        while (!car1.isRaceFinished() || !car2.isRaceFinished()) {
            try {
                Thread.sleep(1000); // Обновление каждую секунду

                // Обновление общего времени на основании timeElapsed
                double currentTime = Math.round(car1.getTimeElapsed());
                if (currentTime > lastTime) {
                    lastTime = currentTime;

                    // Вывод информации о гонке
                    System.out.println("Time: " + String.format("%.2f", currentTime) + " seconds");

                    if (car1.isRefueling()) {
                        System.out.println(car1.getDriverName() + " is refueling...");
                    } else {
                        System.out.println(car1.getDriverName() + " - Distance: " + String.format("%.2f", car1.getDistanceCovered()) + " meters");
                    }

                    if (car2.isRefueling()) {
                        System.out.println(car2.getDriverName() + " is refueling...");
                    } else {
                        System.out.println(car2.getDriverName() + " - Distance: " + String.format("%.2f", car2.getDistanceCovered()) + " meters");
                    }
                }

            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }

        // Вывод результатов с округлением до двух знаков после запятой
        System.out.println("Race finished!");
        System.out.println(car1.getDriverName() + " finished in " + String.format("%.2f", car1.getTimeElapsed()) + " seconds.");
        System.out.println(car2.getDriverName() + " finished in " + String.format("%.2f", car2.getTimeElapsed()) + " seconds.");
    }
}