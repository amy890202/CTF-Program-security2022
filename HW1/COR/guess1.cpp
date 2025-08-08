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
		//做shift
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
	vector<unsigned int> list_lfsr1;
	vector<unsigned int> list_lfsr2({ 1, 0, 1, 1, 1, 0, 1, 0, 0, 0, 1, 0, 0, 1, 1, 1, 0, 1, 0, 1, 1, 1, 0 });
	vector<unsigned int> list_lfsr3({ 0, 1, 1, 1, 0, 1, 0, 1, 0, 0, 0, 1, 0, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 0, 0 });
	unsigned long long tmp = (unsigned long long)pow(2, 27);
	for (unsigned long long i = 0; i < tmp; i++) {
		vector<unsigned int> guess_lfsr1(tolist(i, 27));
		LFSR lfsr1({ 0, 13, 16, 26 }, guess_lfsr1);
		LFSR lfsr2({ 0, 5, 7, 22 }, list_lfsr2);
		LFSR lfsr3({ 0, 17, 19, 24 }, list_lfsr3);
		triLFSR cipher(&lfsr1, &lfsr2, &lfsr3);
		for (unsigned int j = 0; j < 232; j++) cipher.getbit();
		int success = 1;
		for (unsigned int j = 0; j < 200; j++) {
			if (cipher.getbit() != output_result[j]) {
				success = 0;
				break;
			}
		}
		if (success) {
			list_lfsr1.assign(guess_lfsr1.begin(), guess_lfsr1.end());
			break;
		}
	}
	
	for (unsigned long long i = 0; i < list_lfsr1.size(); i++)
		printf("%d, ", list_lfsr1[i]);
	return 0;
}
