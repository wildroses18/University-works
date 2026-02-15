//1
//#include <iostream>
//using namespace std;
//int main() 
//{
//	int a,b,c;
//	cin >> a >> b >> c;
//	cout << (c-a)/b << endl;
//}
//2
#include <iostream>
using namespace std;
int main()
{
	int m,k=0,n=0;
	cin >> m;
	if (m<3)
	{
		cout << "0 0" << endl;
		return 0;
	}
	if (m%3==0 || m%4==0)
	{
		if (m%3==0)
			k=m/3;
		else
			n=m/4;
	}
	else
	{
		while (m%3!=0)
		{
			m-=4;
			n++;
			k=m/3;
			if (m<3)
				break;	
		}
	}
	cout << k << " " << n << endl;
}