import java.io.BufferedReader;
import java.io.IOException;
import java.io.InputStreamReader;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

class Solve {

  public static long solve(List<Character> itinerary) {
    long totalDistance = 0;

    Map<Character, Integer> distances = new HashMap<>();
    String possibleDest = "roygbv";

    for (int idx = 0; idx < possibleDest.length(); idx++) {
      distances.put(possibleDest.charAt(idx), idx);
    }
    char prev = 'r';

    for (char curr : itinerary) {
      int distance = distances.get(curr) - distances.get(prev);
      if (distance <= 0)
        distance = 6 + distance;

      totalDistance += distance;
      prev = curr;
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
