#include <iostream>
#include <string>
#include <algorithm>
#include <vector>
using namespace std;
int main()
{
	int n,*a,i,sum=0;
	cin >> n;
	a=new int[n];
	vector <int> b(n);
	for (i=0;i<n;i++)
	{
		a[i]=i+1;
		b[i]=i+1;
	}
	do{
		for (i=0;i<n;i++)
			if (a[i]==b[i])
			{
				sum++;
				break;
			}
	}while(next_permutation(b.begin(),b.end()));
	cout << sum << endl;
}