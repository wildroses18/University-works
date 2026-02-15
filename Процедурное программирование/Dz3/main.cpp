//1
//#include <iostream>
//using namespace std;
//int main()
//{
//  float m,s,p,n,r,i,r1;
//  cin >> s >> p >> n;
//  r=p/100;
//  r+=1;
//  r1=r;
//  for (i=1;i<n;i++)
//    r*=r1;
//  r1-=1;
//  m=(s*r1*r)/(12*(r-1));
//  cout << m << endl;
//}
//2
//#include <iostream>
//using namespace std;
//int main()
//{
//  float m,m1,s,p,n,r,i,r1;
//  cin >> s >> m >> n;
//  for (p=1;p<=100;p++)
//  {
//    r=p/100;
//    r+=1;
//    r1=r;
//    for (i=1;i<n;i++)
//      r*=r1;
//    r1-=1;
//    m1=(s*r1*r)/(12*(r-1));
//    if (m1==m)
//    {
//      cout << p << "%" << endl;
//      break;
//    }
//  }
//}
//3
//#include <iostream>
//#include <fstream>
//using namespace std;
//int main()
//{
//	ifstream in("3.txt");
//	string s;
//	getline (in, s);
//	cout << s << endl;
//}
//4
//#include <iostream>
//#include <fstream>
//using namespace std;
//int main()
//{
//	ifstream in("4.txt");
//	int i,flag=0;
//	string s,s1="";
//	getline (in, s);
//	for (i=0;i<s.size();i++)
//	{
//		if (s[i]>=48 && s[i]<=57)
//		{
//			flag=1;
//			s1+=s[i];
//		}
//		else
//		{
//			if (flag==1)
//				cout << s1 << endl;
//			s1="";
//			flag=0;
//		}
//	}
//	if (flag==1)
//		cout << s1 << endl;
//}
//5
//#include <iostream>
//using namespace std;
//int main()
//{
//	string s;
//	getline(cin,s);
//	int flag,i;
//	while (1)
//	{
//		flag=0;
//		for (i=0;i<s.size()-1;i++)
//		{
//			if (s[i]>s[i+1])
//			{
//				swap(s[i],s[i+1]);
//				flag=1;
//				break;
//			}
//		}
//		if (flag==0)
//			break;
//	}
//	cout << s << endl;
//}