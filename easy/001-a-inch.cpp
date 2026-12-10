// Problem: A - Inch
// Issue: #1

#include <bits/stdc++.h>
using namespace std;
int main()
{
        int a , b;  cin>>a >> b;
        float x = a * 2.54 ;
        cout << (x>b ? "A" : "B") ;
    
    return 0;
}
