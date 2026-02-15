import java.util.*;

public class MyArrayList<E> {
    private Node<E> head; // Голова списка
    private Node<E> tail; // Хвост списка
    private int size;     // Размер списка

    // Узел связного списка
    private static class Node<E> {
        E data;
        Node<E> next;

        Node(E data) {
            this.data = data;
        }
    }

    // Добавление элемента в конец списка
    public void add(E element) {
        Node<E> newNode = new Node<>(element);
        if (head == null) { // Если список пуст
            head = newNode;
            tail = head;
        } else {
            tail.next = newNode;
            tail = newNode;
        }
        size++;
    }

    // Получение элемента по индексу
    public E get(int index) {
        if (index < 0 || index >= size)
            throw new IndexOutOfBoundsException("Индекс вне допустимого диапазона");

        Node<E> current = head;
        for (int i = 0; i < index; i++) {
            current = current.next;
        }
        return current.data;
    }

    // Удаление элемента по индексу
    public E remove(int index) {
        if (index < 0 || index >= size)
            throw new IndexOutOfBoundsException("Индекс вне допустимого диапазона");

        E removedData;
        if (index == 0) { // Удаление головы
            removedData = head.data;
            head = head.next;
        } else {
            Node<E> prev = head;
            for (int i = 0; i < index - 1; i++) {
                prev = prev.next;
            }
            removedData = prev.next.data;
            prev.next = prev.next.next;

            if (index == size - 1) { // Если удаляем последний элемент
                tail = prev;
            }
        }
        size--;
        return removedData;
    }

    // Получение размера
    public int size() {
        return size;
    }

    // Проверка списка на пустоту
    public boolean isEmpty() {
        return size == 0;
    }

    // Печать всех элементов
    public void printList() {
        Node<E> current = head;
        while (current != null) {
            System.out.print(current.data + " ");
            current = current.next;
        }
        System.out.println();
    }

    public static void main(String[] args) {
        MyArrayList<Integer> list = new MyArrayList<>();
        list.add(10);
        list.add(20);
        list.add(30);

        System.out.println("Элемент по индексу 1: " + list.get(1)); // 20
        list.remove(1);
        System.out.println("После удаления: ");
        list.printList(); // 10 30
        System.out.println("Размер списка: " + list.size()); // 2
    }
}