import java.util.LinkedList;
import java.util.Queue;

public class StackOnQueue {
    private Queue<Integer> queue1;
    private Queue<Integer> queue2;

    public StackOnQueue() {
        this.queue1 = new LinkedList<>();
        this.queue2 = new LinkedList<>();
    }

    // Метод для добавления элемента на вершину стека
    public void push(int x) {
        // Добавляем новый элемент в queue2
        queue2.offer(x);

        // Переносим все элементы из queue1 в queue2
        while (!queue1.isEmpty()) {
            queue2.offer(queue1.poll());
        }

        // Меняем имена очередей
        Queue<Integer> temp = queue1;
        queue1 = queue2;
        queue2 = temp;
    }

    // Метод для удаления элемента с вершины стека и возврата его
    public int pop() {
        if (empty()) {
            throw new IllegalStateException("Stack is empty");
        }
        return queue1.poll();
    }

    // Метод для получения элемента на вершине стека
    public int top() {
        if (empty()) {
            throw new IllegalStateException("Stack is empty");
        }
        return queue1.peek();
    }

    // Метод для проверки, пуст ли стек
    public boolean empty() {
        return queue1.isEmpty();
    }

    // Метод для получения строкового представления всех элементов стека
    public String toString() {
        return queue1.toString();
    }

    // Пример использования стека
    public static void main(String[] args) {
        StackOnQueue stack = new StackOnQueue();
        stack.push(1);
        stack.push(2);
        stack.push(3);
        System.out.println("Стек после добавления элементов: " + stack);
        System.out.println("На вершине стека: " + stack.top());
        System.out.println("Удаляем элемент с вершины: " + stack.pop());
        System.out.println("Стек после удаления элемента: " + stack);
        System.out.println("Стек пуст? " + stack.empty());
    }
}