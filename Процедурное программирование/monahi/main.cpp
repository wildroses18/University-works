#include <iostream>
#include <vector>
using namespace std;
int main() 
{
	int n,maxmon,i,j,a,b,c,d,k,k1,flag,vybor,m,m1,flagk,flagm,ik,im;
	cout << "vvedyte kolvo izvestnyh strok i max nomer monaha-uchitelya: ";
	cin >> n >> maxmon;
	vector <vector<int>> mon(maxmon,vector<int>(3));
	cout << "vvedyte monahov: " << endl;
	for (i=0;i<n;i++)
	{
		cin >> a >> b >> c >> d;
		mon[a-1][0]=a;
		mon[a-1][1]=b;
		mon[a-1][2]=c;
		mon[a-1][3]=d;
	}
//	for (i=0;i<mon.size();i++)
//	{
//		cout << mon[i][0] << " " << mon[i][1] << " " << mon[i][2] << " " << mon[i][3] << endl;
//	}
	while (1)
	{
		cout << "vvedyte 1 ili 2: ";
		cin >> vybor;
		if (vybor==1)
		{
			cout << "vvedyte nomer monaha: ";
			cin >> k;
			vector <int> uchit(mon.size());
			flag=0;
			for (i=0;i<mon.size();i++)
			{
				for (j=0;j<4;j++)
					if(mon[i][j]==k)
					{
						flag=1;
						uchit[0]=i+1;
						k=i+1;
						break;
					}
				if (flag==1)
					break;
			}
			if (flag==1)
			{
				k1=k;
				j=1;
				for (i=k-1;i>0;i--)
				{
					if (mon[i][1]==k1 || mon[i][2]==k1 || mon[i][3]==k1)
					{
						uchit[j]=i+1;
						k1=i;
						j++;
					}
				}
				for (i=0;i<mon.size();i++)
				{
					if (uchit[i]==0)
						break;
					cout << uchit[i] << " ";
				}
			}
			else
				cout << "ne monah" << endl;
		}
		else
		{
			cout << "vvedyte nomer monahov: ";
			cin >> k >> m;
			vector <int> uchit1(mon.size());
			vector <int> uchit2(mon.size());
			flagk=0;
			for (i=0;i<mon.size();i++)
			{
				for (j=0;j<4;j++)
					if(mon[i][j]==k)
					{
						flagk=1;
						uchit1[0]=i+1;
						k=i+1;
						break;
					}
				if (flagk==1)
					break;
			}
			if (flagk==1)
			{
				k1=k;
				j=1;
				for (i=k-1;i>0;i--)
				{
					if (mon[i][1]==k1 || mon[i][2]==k1 || mon[i][3]==k1)
					{
						uchit1[j]=i+1;
						k1=i;
						j++;
					}
				}
				for (i=0;i<mon.size();i++)
				{
					if (uchit1[i]==0)
					{
						ik=i;
						break;
					}
					cout << uchit1[i] << " ";
				}
			}
			else
			{
				cout << "ne monah " << k << endl;
				continue;
			}
			cout << endl;
			flagm=0;
			for (i=0;i<mon.size();i++)
			{
				for (j=0;j<4;j++)
					if(mon[i][j]==m)
					{
						flagm=1;
						uchit2[0]=i+1;
						m=i+1;
						break;
					}
				if (flagm==1)
					break;
			}
			if (flagm==1)
			{
				m1=m;
				j=1;
				for (i=m-1;i>0;i--)
				{
					if (mon[i][1]==m1 || mon[i][2]==m1 || mon[i][3]==m1)
					{
						uchit2[j]=i+1;
						m1=i;
						j++;
					}
				}
				for (i=0;i<mon.size();i++)
				{
					if (uchit2[i]==0)
					{
						im=i;
						break;
					}
					cout << uchit2[i] << " ";
				}
			}
			else
			{
				cout << "ne monah " << m << endl;
				continue;
			}
			cout << endl;
			flag=0;
			for (i=0;i<=ik;i++)
			{
				for (j=0;j<=im;j++)
				{
					if (uchit1[i]==uchit2[j])
					{
						flag=1;
						cout << uchit2[j] << endl;
						break;
					}
				}
				if (flag==1)
					break;
			}
			if (flag==0)
				cout << "net obshih" << endl;
		}
	}
}