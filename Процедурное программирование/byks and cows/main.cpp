#include <iostream>
#include <cstdlib>
#include <ctime>
#include <algorithm>
#include <string>
using namespace std;
//int plusses(int g,int i)
//{
//	int i=0;
//	while()
//}
bool razn(int n)
{
	int i=n%10,k=(n/10)%10,l=(n/100)%10,m=(n/1000);
	if (i==k || i==l || i==m || k==l || k==m || l==m)
		return 0;
	return 1;
}
int main()
{
	srand(time(NULL));
	int i,g,plus,minus,chislo;
	while (razn(g)!=1)
	{
		i=1000+rand()%9000,g=1000+rand()%9000;
	}
//	cout << g << endl;
	while (1)
	{
		plus=0;
		minus=0;
		int i,j;
		cin >> chislo;
		string s2=to_string(g),s1=to_string(chislo);
		for (i=0;i<4;i++)
			for (j=0;j<4;j++)
				if (s1[i]==s2[j])
				{
					if (i==j)
						plus++;
					else
						minus++;
				}
		if (plus==4)
		{
			cout << "You won" << endl;
			break;
		}
		else
			cout << plus << " " << minus << endl;
	}
}