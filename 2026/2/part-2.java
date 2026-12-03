import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class Solve {
  public static long solve(List<Character> path) {
    Map<Character, Integer> orderedCheckpoints = new HashMap<>();
    String checkpoints = "roygbv";
    for (int idx = 0; idx < checkpoints.length(); idx++) {
      orderedCheckpoints.put(checkpoints.charAt(idx), idx);
    }

    Map<Character, Integer> counts = new HashMap<>();
    for (char c : path) {
      counts.put(c, counts.getOrDefault(c, 0) + 1);
    }

    char prev = 'r';
    long totalDistance = 0;
    for (char c : "rvbgyo".toCharArray()) {
      if (counts.containsKey(c)) {
        int distance = orderedCheckpoints.get(c) - orderedCheckpoints.get(prev);
        if (distance <= 0) {
          distance += 6;
        }

        totalDistance += distance;
        totalDistance += 6L * (counts.get(c) - 1);
        prev = c;
      }
    }

    return totalDistance;
  }
}

class Solution {
  public static void main(String[] args) throws IOException {
    BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
    List<Character> path = new ArrayList<>();
    String line;

    while ((line = br.readLine()) != null && !line.isEmpty()) {
      path.clear();
      for (char c : line.toCharArray()) {
        path.add(c);
      }
    }

    System.out.println(Solve.solve(path));
  }
}
