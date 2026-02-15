////1
//#include <iostream>
//#include <fstream>
//using namespace std;
//int main()
//{
//	ifstream in("in.txt");
//	int sum=0,n;
//	in.open("in.txt");
//	in.close();
//	in.open("in.txt");
//	while (in >> n)
//	{
//		sum+=n;
//	}
//	cout << sum << endl;
//}
//2
//#include <iostream>
//using namespace std;
//int f(int n)
//{
//	if (n>0)
//		return 1;
//	if (n==0)
//		return 0;
//	else
//		return -1;
//}
//int main() 
//{
//	int i;
//	cin >> i;
//	cout << f(i) << endl;
//}
//3
//#include <iostream>
//using namespace std;
//float pr(float a, float b)
//{
//	return a*b;
//}
//float tr(float a, float h)
//{
//	return a*h/2;
//}
//float kr(float r)
//{
//	return 3.14*r*r;
//}
//int main()
//{
//	int x;
//	float a,b,h,r;
//	cin >> x;
//	switch(x)
//	{
//		case 1:
//		{	
//			cin >> a >> b;
//			cout << pr(a,b) << endl;
//			break;
//		}
//		case 2:
//		{	
//			cin >> a >> h;
//			cout << tr(a,h) << endl;
//			break;
//		}
//		case 3:
//		{	
//			cin >> r;
//			cout << kr(r) << endl;
//			break;
//		}
//		default:
//			cout << "wrong number" << endl;
//	}
//}
//4
//#include <iostream>
//using namespace std;
//int main()
//{
//	char A[13][30];
//	int i,j;
//	for (i=0;i<13;i++)
//		for (j=0;j<30;j++)
//		{
//			if (i<6 && j<8)
//				A[i][j]='*';
//			else
//				A[i][j]='_';
//		}
//	for (i=0;i<13;i++)
//	{
//		for (j=0;j<30;j++)
//			cout << A[i][j];
//		cout << endl;
//	}
//}
//5
//#include <iostream>
//using namespace std;
//int main()
//{
//	string A[51][101];
//	int i,j,flag=0;
//	for (i=0;i<51;i++)
//		for (j=0;j<101;j++)
//		{
//			if (j==50 || i==25)
//			{
//				if (j==50)
//					A[i][j]='|';
//				if (i==25 && j!=50)
//					A[i][j]='-';
//			}
//			else
//			A[i][j]=' ';
//		}
//	A[0][50]='y';
//	A[25][50]='+';
//	A[24][100]='x';
//	i=17;
//	for (j=0;j<101;j+=2)
//	{
//		if (i==17)
//			flag=0;
//		if (flag==0)
//			i++;
//		if (flag==1)
//			i--;
//		if (i==34)
//		{
//			flag=1;
//			A[i-1][j]='_';
//			continue;
//		}
//		if (i==17)
//			A[i][j]='_';
//		else
//			A[i][j]='*';
//		
//	}
//	for (i=0;i<51;i++)
//	{
//		for (j=0;j<101;j++)
//			cout << A[i][j];
//		cout << endl;
//	}
//}
//6
#include <iostream>
#include <cmath>
#include <string>
#include <algorithm>
#include <cstdlib>
using namespace std;
int roma(char s)
{
	switch (s)
	{
		case 'I':
			return 1;
			break;
		case 'V':
			return 5;
			break;
		case 'X':
			return 10;
			break;
		case 'L':
			return 50;
			break;
		case 'C':
			return 100;
			break;
		case 'D':
			return 500;
			break;
		case 'M':
			return 1000;
			break;
		default:
			return 0;
	}
}
int main()
{
	int sum=0,lastsymbol,i,c,m,l,k,n,flag=0;
	string s;
	char s1;
	getline (cin,s);
	c=s[s.size()-1];
	sum+=roma(c);
	lastsymbol=sum;
	m=s.find("IIII");
	l=s.find("XXXX");
	k=s.find("CCCC");
	for (i=s.size()-2;i>=0;i--)
	{
		if (m>=0 || l>=0 || k>=0)
		{
			cout << "fault" << endl;
			flag=1;
			break;
		}
		s1=s[i];
		c=roma(s1);
		if ((lastsymbol==c && (c==5 || c==50 || c==500)) || (c*2==lastsymbol) || (lastsymbol>c*5 && c!=10 && c!=1 && c!=100))
		{
			cout << "fault" << endl;
			flag=1;
			break;
		}
		if (c<lastsymbol)
			sum-=c;
		else
			sum+=c;
		lastsymbol=c;
	}
	if (flag==0)
		cout << sum << endl;
}
//7
//#include <iostream>
//#include <cmath>
//using namespace std;
//int f(int num, int m, int b, int c)
//{
//	if (num==0)
//	      return 0;
//	else
//	      return ((m*f (num-1, m, b, c) +b) %c);
//}
//int main()
//{
//	int i, num, m=37, b=3, c=64, m1 = 25173, b1= 13849, c1 = 65537;
//	cin >> num;
//	for (i=0; i<num;i++)
//	     cout << f(i, m, b, c) << " ";
//	cout << endl; 
//	for (i=0; i<num;i++)
//	     cout << f(i, m1, b1, c1) << " ";
//}
//8
//#include <iostream>
//#include <cmath>
//using namespace std;
//int main()
//{
//	int n=3,m=4,k=2,i,j,l,maxs=0,mins=10000,maxk=0,mink=1000;
//	float sum1,sum2,obshsumsk=0,obshsumbk=0;
//	double A[n][m]={{5,2,0,10},{3,5,2,5},{20,0,0,0}};
//	double B[m][k]={{1.20,0.50},{2.80,0.40},{5.00,1.00},{2.00,1.50}};
//	double C[n][k]={{0}};
//	for (i=0;i<n;i++)
//	{
//		sum1=0;
//		sum2=0;
//		for (j=0;j<m;j++)
//		{
//			sum1+=A[i][j]*B[j][0];
//			sum2+=A[i][j]*B[j][1];
//		}
//		C[i][0]=sum1; 
//		C[i][1]=sum2;
//	}
//	for (i=0;i<n;i++)
//	{
//		for (j=0;j<k;j++)
//			cout << C[i][j] << " ";
//		cout << endl;
//	}
//	cout << endl;
//	for (i=0;i<n;i++)
//	{
//		if (C[i][0]>maxs)
//		{
//			m=i+1;
//			maxs=C[i][0];
//		}
//		if (C[i][0]<mins)
//		{
//			l=i+1;
//			mins=C[i][0];
//		}
//		if (C[i][1]>maxk)
//		{
//			sum1=i+1;
//			maxk=C[i][1];
//		}
//		if (C[i][1]<mink)
//		{
//			sum2=i+1;
//			mink=C[i][1];
//		}
//	}
//	cout << m << " " << l << endl;
//	cout << sum1 << " " << sum2 << endl;
//	for (i=0;i<n;i++)
//	{
//		for (j=0;j<k;j++)
//		{
//			obshsumsk+=C[i][j];
//			if (j==0)
//				obshsumbk+=C[i][j];
//		}
//	} 
//	cout << obshsumbk << endl;
//	cout << obshsumsk-obshsumbk << endl;
//	cout << obshsumsk << endl;
//}
//9
//#include <iostream>
//#include <string>
//#include <cmath>
//using namespace std;
//int ten(string x,int p)
//{
//	int i=0,t=0,j=x.size()-1,k=0;
//	string s;
//	while (j>=0)
//	{
//		s=x[j];
//		if (k>=p)
//			return 0;
//		if (s=="A")
//		{
//			k=10;
//			i+=k*pow(p,t);
//			t++;
//			j--;
//			continue;
//		}
//		if (s=="B")
//		{
//			k=11;
//			i+=k*pow(p,t);
//			t++;
//			j--;
//			continue;
//		}
//		if (s=="C")
//		{
//			k=12;
//			i+=k*pow(p,t);
//			t++;
//			j--;
//			continue;
//		}
//		if (s=="D")
//		{
//			k=13;
//			i+=k*pow(p,t);
//			t++;
//			j--;
//			continue;
//		}
//		if (s=="E")
//		{
//			k=14;
//			i+=k*pow(p,t);
//			t++;
//			j--;
//			continue;
//		}
//		if (s=="F")
//		{
//			k=15;
//			i+=k*pow(p,t);
//			t++;
//			j--;
//			continue;
//		}
//		k=stoi(s);
//		i+=k*pow(p,t);
//		t++;
//		j--;
//	}
//	return i;
//}
//string per(int x, int p)
//{
//	string ss="";
//	int i;
//	while (x>0)
//	{
//		i=x%p;
//		if (i==10)
//			ss+="A";
//		if (i==11)
//			ss+="B";
//		if (i==12)
//			ss+="C";
//		if (i==13)
//			ss+="D";
//		if (i==14)
//			ss+="E";
//		if (i==15)
//			ss+="F";
//		if (i>=0 && i<10)
//			ss+=to_string(i);
//		x/=p;
//	}
//	return ss;
//}
//int main()
//{
//	int i,j,p1,p2;
//	string s,s1="",x;
//	cin >> x >> p1 >> p2;
//	j=ten(x,p1);
//	if (j==0)
//		cout << "wrong number" << endl;
//	else
//	{
//		s=per(j,p2);
//		for (i=s.size()-1;i>=0;i--)
//			s1+=s[i];
//		cout << s1 << endl;
//	}
//}