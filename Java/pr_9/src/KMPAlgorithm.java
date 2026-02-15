public class KMPAlgorithm
{

    private static int[] buildPrefixFunction(String pattern)
    {
        int[] prefixFunction = new int[pattern.length()];
        prefixFunction[0] = 0;
        int j = 0;

        for (int i = 1; i < pattern.length(); i++)
        {
            while (j > 0 && pattern.charAt(j) != pattern.charAt(i))
                j = prefixFunction[j - 1];
            if (pattern.charAt(j) == pattern.charAt(i))
                j++;
            prefixFunction[i] = j;
        }

        return prefixFunction;
    }

    public static int findSubstring(String text, String pattern)
    {
        int[] prefixFunction = buildPrefixFunction(pattern);
        int k = 0;

        for (int l = 0; l < text.length(); l++)
        {
            while (k > 0 && pattern.charAt(k) != text.charAt(l))
                k = prefixFunction[k - 1];
            if (pattern.charAt(k) == text.charAt(l))
                k++;
            if (k == pattern.length())
                return l - pattern.length() + 2;
        }
        return -1;
    }

    public static void main(String[] args)
    {
        String text = "abcabeabcabcabd";
        String pattern = "abcabd";

        int index = findSubstring(text, pattern);
        if (index != -1)
            System.out.println("Подстрока найдена, начиная с индекса: " + index);
        else
            System.out.println("Подстрока не найдена.");
    }
}