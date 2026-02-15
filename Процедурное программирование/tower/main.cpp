#include <iostream>
using namespace std;
void tower(int n,int b,int e,int c)
{
	if (n>1)
	{
		tower(n-1,b,c,e);
		cout << b << " -> " << e << endl;
		tower(n-1,c,e,b);
	}
	else
		cout << b << " -> " << e << endl;
}
int main() 
{
	int n;
	cin >> n;
	tower(n,1,3,2);
}