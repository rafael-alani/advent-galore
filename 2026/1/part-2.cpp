#include <iostream>
#include <string>
#include <vector>
#include <unordered_map>
#include <algorithm>
#include <algorithm>
using namespace std;

int solve(const vector<int>& numbers) {
  unordered_map<int, int> counts;

  for (int n: numbers)
    counts[n]++;

  vector<pair<int, int>> entries(counts.begin(), counts.end());
  
  sort(entries.begin(), entries.end(), [](const auto& a, const auto& b) {
      return b.second > a.second;
  });

  long product = 1L;
  for (int i = 0; i < 3 and i < entries.size(); i++) 
    product *= entries[i].first;

  return product;
}

int main() {
  string line;
  
  vector<int> numbers;
  while(getline(cin, line) and line != "") {
    numbers.push_back(stoi(line));
  }

  int result = solve(numbers);

  cout << result << "\n";

  return 0;
}
