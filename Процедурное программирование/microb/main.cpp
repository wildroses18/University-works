#include <iostream>
#include <fstream>
using namespace std;
int main() 
{
	ifstream in("in.txt");
	int i=0,j,a[21][21],b[21][21],pok,tp=1,nb;
	string s;
	while (i<21)
	{
		getline(in,s);
		for (j=0;j<s.size();j++)
		{
			if (s[j]=='x')
			{
				a[i][j]=1;
				b[i][j]=1;
			}
			else
			{
				a[i][j]=0;
				b[i][j]=0;
			}
		}
		i++;
	}
	cin >> pok;
	for(i=0;i<21;i++)
	{
		for (j=0;j<21;j++)
			cout << a[i][j] << " ";
		cout << endl;
	}
	cout << endl;
	while(tp!=pok)
	{
		tp++;
		for (i=0;i<21;i++)
		{
			for (j=0;j<21;j++)
			{
				nb=0;
				if (i==0 || j==0 || i==20 || j==20)
				{
					if (i==0 && j==0)
					{
						if (a[0][1]>0)
							nb++;
						if (a[1][1]>0)
							nb++;
						if (a[1][0]>0)
							nb++;
					}
					if (i==0 && j==20)
					{
						if (a[0][19]>0)
							nb++;
						if (a[1][19]>0)
							nb++;
						if (a[1][20]>0)
							nb++;
					}
					if (i==20 && j==0)
					{
						if (a[19][0]>0)
							nb++;
						if (a[19][1]>0)
							nb++;
						if (a[20][1]>0)
							nb++;
					}
					if (i==20 && j==20)
					{
						if (a[19][20]>0)
							nb++;
						if (a[19][19]>0)
							nb++;
						if (a[20][19]>0)
							nb++;
					}
					if (i==0 && (j>0 && j<20))
					{
						if (a[0][j-1]>0)
							nb++;
						if (a[1][j-1]>0)
							nb++;
						if (a[1][j]>0)
							nb++;
						if (a[1][j+1]>0)
							nb++;
						if (a[0][j+1]>0)
							nb++;
					}
					if (i==20 && (j>0 && j<20))
					{
						if (a[20][j-1]>0)
							nb++;
						if (a[19][j-1]>0)
							nb++;
						if (a[19][j]>0)
							nb++;
						if (a[19][j+1]>0)
							nb++;
						if (a[20][j+1]>0)
							nb++;
					}
					if (j==20 && (i>0 && i<20))
					{
						if (a[i-1][20]>0)
							nb++;
						if (a[i-1][19]>0)
							nb++;
						if (a[i][19]>0)
							nb++;
						if (a[i+1][19]>0)
							nb++;
						if (a[i+1][20]>0)
							nb++;
					}
					if (j==0 && (i>0 && i<20))
					{
						if (a[i-1][0]>0)
							nb++;
						if (a[i-1][1]>0)
							nb++;
						if (a[i][1]>0)
							nb++;
						if (a[i+1][1]>0)
							nb++;
						if (a[i+1][0]>0)
							nb++;
					}
				}
				else
				{
					if (a[i-1][j-1]>0)
						nb++;
					if (a[i-1][j]>0)
						nb++;
					if (a[i-1][j+1]>0)
						nb++;
					if (a[i][j+1]>0)
						nb++;
					if (a[i+1][j+1]>0)
						nb++;
					if (a[i+1][j]>0)
						nb++;
					if (a[i+1][j-1]>0)
						nb++;
					if (a[i][j-1]>0)
						nb++;
				}
				if (((nb<2 || nb>3) && a[i][j]!=0) || a[i][j]==12)
					b[i][j]=-1;
			}
		}
		for (i=0;i<21;i++)
			for (j=0;j<21;j++)
			{
				b[i][j]++;
				a[i][j]=b[i][j];
			}
		for(i=0;i<21;i++)
		{
			for (j=0;j<21;j++)
				cout << a[i][j] << " ";
			cout << endl;
		}
		cout << endl;
	}
}