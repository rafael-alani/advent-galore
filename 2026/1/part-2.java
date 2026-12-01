import java.io.*;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.stream.*;

class Solve {
  public static Integer solve(List<Integer> numbers) {
    Map<Integer, Integer> counts = new HashMap<>();

    for (Integer n : numbers) {
      counts.put(n, counts.getOrDefault(n, 0) + 1);
    }

    return counts.entrySet().stream().sorted((a, b) -> Integer.compare(a.getValue(), b.getValue()))
        .limit(3)
        .map(Map.Entry::getKey)
        .reduce(1, (acc, x) -> acc * x);
  }
}

class Solution {
  public static void main(String[] args) throws IOException {
    BufferedReader br = new BufferedReader(new InputStreamReader(System.in));

    List<Integer> numbers = new ArrayList<>();
    String line;
    while ((line = br.readLine()) != null && !line.isBlank()) {
      numbers.add(Integer.parseInt(line.trim()));
    }

    int sol = Solve.solve(numbers);

    System.out.println(sol);

  }
}
