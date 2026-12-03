#include <iostream>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

long long solve(const vector<char>& path) {
  unordered_map<char, int> ordered_checkpoints;
  string checkpoints = "roygbv";
  for (size_t idx = 0; idx < checkpoints.size(); idx++) {
    ordered_checkpoints[checkpoints[idx]] = idx;
  }

  unordered_map<char, long long> counts;
  for (char c : path) {
    counts[c]++;
  }

  char prev = 'r';
  long long total_distance = 0;
  for (char c : string("rvbgyo")) {
    if (counts.count(c)) {
      int distance = ordered_checkpoints.at(c) - ordered_checkpoints.at(prev);
      if (distance <= 0) {
        distance += 6;
      }

      total_distance += distance;
      total_distance += 6 * (counts.at(c) - 1);
      prev = c;
    }
  }

  return total_distance;
}

int main() {
  vector<char> path;
  string line;
  while (getline(cin, line)) {
    if (!line.empty() && line.back() == '\r') {
      line.pop_back();
    }
    if (line.empty()) {
      break;
    }
    path.assign(line.begin(), line.end());
  }

  cout << solve(path) << '\n';
  return 0;
}
