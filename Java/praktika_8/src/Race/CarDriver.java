package Race;

public class CarDriver extends Thread {
    private final String driverName;
    private final double maxSpeed; // Максимальная скорость в м/с
    private final double acceleration; // Ускорение в м/с^2
    private final double fuelTime; // Время беспрерывной езды в секундах
    private final double refuelTime; // Время заправки в секундах
    private final double raceDistance; // Дистанция гонки в метрах

    private double currentSpeed = 0.0;
    private double distanceCovered = 0.0;
    private double timeElapsed = 0.0;
    private double fuelRemaining = 0.0;

    private Boolean raceFinished = false;
    private boolean isRefueling = false;

    public CarDriver(String driverName, double maxSpeed, double acceleration, double fuelTime, double refuelTime, double raceDistance) {
        this.driverName = driverName;
        this.maxSpeed = maxSpeed;
        this.acceleration = acceleration;
        this.fuelTime = fuelTime;
        this.refuelTime = refuelTime;
        this.raceDistance = raceDistance;
        this.fuelRemaining = fuelTime;
    }

    @Override
    public void run() {
        while (!isRaceFinished()) {
            synchronized (this) {
                if (!isRefueling) {
                    // Ускорение
                    if (currentSpeed < maxSpeed) {
                        currentSpeed += acceleration * 0.1;
                        if (currentSpeed > maxSpeed) {
                            currentSpeed = maxSpeed;
                        }
                    }

                    // Пройденное расстояние
                    double distance = currentSpeed * 0.1;
                    distanceCovered += distance;

                    // Уменьшение топлива
                    fuelRemaining -= 0.1;

                    // Проверка на заправку
                    if (fuelRemaining <= 0) {
                        currentSpeed = 0;
                        isRefueling = true;
                        System.out.println(driverName + " is refueling...");
                        double refuelStartTime = timeElapsed;
                        while (timeElapsed - refuelStartTime < refuelTime) {
                            timeElapsed += 0.1;
                            try {
                                Thread.sleep(100); // Задержка для симуляции времени
                            } catch (InterruptedException e) {
                                e.printStackTrace();
                            }
                        }
                        fuelRemaining = fuelTime;
                        isRefueling = false;
                    }

                    // Проверка на завершение гонки
                    if (distanceCovered >= raceDistance) {
                        raceFinished = true;
                        System.out.println(driverName + " finished the race!");
                    }
                }

                // Увеличение времени
                timeElapsed += 0.1;
            }

            try {
                Thread.sleep(100); // Задержка для симуляции времени
            } catch (InterruptedException e) {
                e.printStackTrace();
            }
        }
    }

    public synchronized boolean isRaceFinished() {
        return raceFinished;
    }

    public synchronized double getTimeElapsed() {
        return timeElapsed;
    }

    public String getDriverName() {
        return driverName;
    }

    public synchronized double getDistanceCovered() {
        return distanceCovered;
    }

    public synchronized boolean isRefueling() {
        return isRefueling;
    }
}