#include <iostream>
#include <algorithm>
#include <vector>
#include <set>
using namespace std;

//слияние
vector <int> merger(set <int> fs, set <int> ss)
{
	vector <int> result;
	for (int a:fs)
		result.insert(result.end(),a);
	for (int a:ss)
		result.insert(result.end(),a);
	sort(begin(result),end(result));
	return result;	
}
	
//объединение
set <int> unification(set <int> fs, set <int> ss)
{
	set <int> result;
	for (int a:fs)
		result.insert(a);
	for (int a:ss)
		result.insert(a);
	return result;	
}
	
//пересечение	
set <int> intersection(set <int> fs, set <int> ss)
{
	set <int> result;
	for (int a:fs)
		if (ss.count(a)==1)
			result.insert(a);
	return result;
}

int main() 
{
	set <int> fs;
	set <int> ss;
	
	int first_size, second_size;
	
	cout << "Введите длину первого множества: ";
	cin >> first_size;
	
	cout << "Введите длину второго множества: ";
	cin >> second_size;
	
	cout << "Введите элементы первого множества: ";
	for (int i=0;i<first_size;i++)
	{
		int a;
		cin >> a;
		fs.insert(a);
	} 
	
	cout << "Введите элементы второго множества: ";
	for (int i=0;i<second_size;i++)
	{
		int a;
		cin >> a;
		ss.insert(a);
	} 

//слияние
	vector <int> merg=merger(fs,ss);
	cout << "Результат слияния двух множеств: ";
	for (int i=0;i<merg.size();i++)
		cout << merg[i] << " ";
	cout << endl;	
	
//объединение
	set <int> unite = unification(fs,ss);
	set<int>::iterator it1; 
	cout << "Результат объединения двух множеств: ";
    for(it1 = unite.begin(); it1 != unite.end(); it1++) 
        cout << (*it1) << " ";
    cout << endl;
        
//пересечение
	set <int> inter = intersection(fs,ss);
	set<int>::iterator it2; 
	cout << "Результат пересечения двух множеств: ";
    for(it2 = inter.begin(); it2 != inter.end(); it2++) 
        cout << (*it2) << " ";
	cout << endl;
}