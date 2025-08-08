#include <iostream>
#include <vector>
#include <math.h>
using namespace std;


vector<unsigned int> tolist(unsigned long long a, unsigned int b) {
	vector<unsigned int> aa;
	for (unsigned int i = 0; i < b; i++) {
		unsigned int tmp = a & 1;
		aa.push_back(tmp);
		a >>= 1;
	}
	return aa;
}

class LFSR {
public:
	vector<unsigned int> tap, state;
	LFSR(vector<unsigned int> a, vector<unsigned int> b) {
		tap.assign(a.begin(), a.end());
		state.assign(b.begin(), b.end());
	}

	unsigned int getbit() {
		unsigned int f = state[tap[0]];
		for (unsigned int i = 1; i < tap.size(); i++)
			f ^= state[tap[i]];
		f &= 1;
		unsigned int x = state[0];
		state.assign(state.begin() + 1, state.end());
		state.push_back(f);
		return x;
	}
};

class triLFSR {
	LFSR *lfsr1, *lfsr2, *lfsr3;
public:
	triLFSR(LFSR *a1, LFSR *a2, LFSR *a3) {
		lfsr1 = a1;
		lfsr2 = a2;
		lfsr3 = a3;
	}
	unsigned int getbit() {
		unsigned int x1 = lfsr1->getbit();
		unsigned int x2 = lfsr2->getbit();
		unsigned int x3 = lfsr3->getbit();
		if (x1) return x2;
		else return x3;
	}
};

int main() {
	vector<unsigned int> output_result({ 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 0, 0, 1, 1, 0, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 1, 1, 0, 1, 1, 1, 0, 1, 0, 1, 0, 1, 1, 0, 0, 0, 0, 1, 0, 0, 1, 1, 1, 1, 0, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 0, 1, 0, 0, 1, 1, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 1, 1, 1, 1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 1, 1, 0, 1, 0, 1, 0, 1, 1, 1, 0, 0, 0, 1, 0, 0, 0, 1, 1, 1, 0, 0, 1, 1, 1, 1, 1, 1, 1, 0, 0, 1, 0, 1, 0, 0, 1, 0, 0, 1 });
	vector<unsigned int> lfsr2_final;
	vector<unsigned int> lfsr3_final;
	unsigned long long tmp = (unsigned long long)pow(2, 27);
	for (unsigned long long i = 0; i < tmp; i++) {
		vector<unsigned int> list_lfsr2(tolist(i, 27));
	
		LFSR lfsr2({ 0, 5, 7, 22 }, list_lfsr2);
		for (unsigned int j = 0; j < 232; j++) lfsr2.getbit();
		int count = 0;
		for (unsigned int j = 0; j < 200; j++) {
			if (lfsr2.getbit() == output_result[j]) {
				count++;
			}
		}
		if (count/200 >0.75) {
			lfsr2_final.assign(list_lfsr2.begin(), list_lfsr2.end());
			break;
		}
	}
	
	for (unsigned long long i = 0; i < lfsr2_final.size(); i++) 
		printf("%d, ", lfsr2_final[i]);
		
		
	for (unsigned long long i = 0; i < tmp; i++) {
		vector<unsigned int> list_lfsr3(tolist(i, 27));
		LFSR lfsr3({0, 17, 19, 24 }, list_lfsr3);
		for (unsigned int j = 0; j < 232; j++) lfsr3.getbit();
		int count = 0;
		for (unsigned int j = 0; j < 200; j++) {
			if (lfsr3.getbit() == output_result[j]) {
				count++;
			}
		}
		if (count/200 >0.75) {
			lfsr3_final.assign(list_lfsr3.begin(), list_lfsr3.end());
			break;
		}
	}
	
	for (unsigned long long i = 0; i < lfsr3_final.size(); i++) 
		printf("%d, ", lfsr3_final[i]);
	return 0;
}
