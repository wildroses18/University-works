//5.5
#include <iostream>
#include <fstream>
#include <algorithm>
using namespace std;
int main() 
{
	ifstream in("in.txt");
	float n,i,k=1,j=0,flag=0;
	in >> i;
	while (in >> n)
	{
		if (n>i && flag==0)
		{
			k++;
			i=n;
			flag=1;
			j=max(j,k);
			continue;
		}
		if (n<i && flag==1)
		{
			k++;
			i=n;
			flag=0;
			j=max(j,k);
			continue;
		}
		else
		{
			if (flag==1 && n>i)
			{
				k=2;
				i=n;
				j=max(j,k);
			}
			else
			{
				flag=0;
				i=n;
				k=1;
			}
		}
	}
	cout << j << endl;
}