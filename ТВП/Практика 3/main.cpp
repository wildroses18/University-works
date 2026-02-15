#include <iostream>
#include <queue>
#include <vector>
#include <string>

using namespace std;

struct Passenger {
    string surname;      
    string destination;    
    string departureDate;  
};

struct Flight {
    int flightNumber;      
    string destination;    
    string date;         
    int availableTickets;   
};

int main() {
    queue<Passenger> passengerQueue;
    vector<Flight> flightList;       
	
    // Добавление информации о рейсах
    int f1,f4;
    string f2,f3;
    while (1)
    {
    	cout << "Введите номер рейса или 0, если рейсов больше нет: ";
    	cin >> f1;
    	if (f1==0)
    		break;
    	cout << "Введите пункт прибытия: ";
    	cin >> f2;
    	cout << "Введите дату вылета: ";
    	cin >> f3;
    	cout << "Введите число билетов: ";
    	cin >> f4;
    	flightList.push_back({f1,f2,f3,f4});
	}
	//	    flightList.push_back({1001, "Москва", "2023-12-01", 5});
	//	    flightList.push_back({1002, "Сочи", "2023-12-01", 0});
	//	    flightList.push_back({1003, "Питер", "2023-12-01", 2});
	
	// Добавление пассажиров в очередь
	string q1,q2,q3;
    while (1)
    {
    	cout << "Введите фамилию пассажира или 0, если пассажиров больше нет: ";
    	cin >> q1;
    	if (q1=="0")
    		break;
    	cout << "Введите пункт прибытия: ";
    	cin >> q2;
    	cout << "Введите дату вылета: ";
    	cin >> q3;
    	passengerQueue.push({q1, q2, q3});
	}
//    passengerQueue.push({"Иванов", "Москва", "2023-12-01"});
//    passengerQueue.push({"Петров", "Сочи", "2023-12-01"});
//    passengerQueue.push({"Сидоров", "Питер", "2023-12-01"});
    
    int i=passengerQueue.size();
    int j=0;
    
    // Обработка очереди пассажиров
    while (j!=i) 
	{
        Passenger currentPassenger = passengerQueue.front(); 
        passengerQueue.pop(); 
        
        bool ticketIssued = false; 

        for (auto& flight : flightList) 
		{
            if (flight.destination == currentPassenger.destination && 
                flight.date == currentPassenger.departureDate && 
                flight.availableTickets > 0) {
                flight.availableTickets--; 
                cout << "Билет выдан: " << currentPassenger.surname << " на рейс номер " << flight.flightNumber << endl;
                ticketIssued = true; 
                break;
            }
        }

        if (!ticketIssued) {
            cout << "Билет не выдан: " << currentPassenger.surname << " - нет доступных мест." << endl;
            passengerQueue.push(currentPassenger);
        }
        j++;
    }
	

    return 0;
}
