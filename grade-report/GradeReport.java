import java.util.Locale;

/** A basic, standalone grade report for Java practice. */
public class GradeReport {
    static double average(int[] marks) {
        if (marks.length == 0) throw new IllegalArgumentException("Enter at least one mark.");
        long sum = 0;
        for (int mark : marks) {
            if (mark < 0 || mark > 100) throw new IllegalArgumentException("Marks must be from 0 to 100.");
            sum += mark;
        }
        return (double) sum / marks.length;
    }
    static String grade(double average) {
        if (average >= 90) return "A";
        if (average >= 75) return "B";
        if (average >= 60) return "C";
        if (average >= 40) return "D";
        return "F";
    }
    static void selfTest() {
        if (average(new int[]{80, 70, 90}) != 80.0) throw new AssertionError("Average");
        if (!grade(90).equals("A")) throw new AssertionError("A boundary");
        if (!grade(40).equals("D")) throw new AssertionError("D boundary");
        if (!grade(39.99).equals("F")) throw new AssertionError("F boundary");
        try {
            average(new int[]{101});
            throw new AssertionError("Invalid mark accepted");
        } catch (IllegalArgumentException expected) { }
        System.out.println("5 tests passed");
    }
    public static void main(String[] args) {
        if (args.length == 1 && args[0].equals("--self-test")) {
            selfTest();
            return;
        }
        try {
            int[] marks = new int[args.length];
            for (int i = 0; i < args.length; i++) marks[i] = Integer.parseInt(args[i]);
            double mean = average(marks);
            System.out.printf(Locale.ROOT, "Subjects: %d%nAverage: %.2f%%%nGrade: %s%n",
                    marks.length, mean, grade(mean));
        } catch (IllegalArgumentException ex) {
            System.err.println("Error: " + ex.getMessage());
            System.exit(2);
        }
    }
}
