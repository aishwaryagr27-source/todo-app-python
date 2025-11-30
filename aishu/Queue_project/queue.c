#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define MAX 50 

char queue[MAX][30];
int front = -1, rear = -1;
int size;

int isFull() { return (rear == size - 1); }
int isEmpty() { return (front == -1 || front > rear); }

void enqueue(char name[]) {
    if (isFull()) {
        printf("\nQueue is full! Cannot add more customers.\n");
        return;
    }
    if (front == -1) front = 0;
    rear++;
    strcpy(queue[rear], name);
    printf("\n%s added to the queue.\n", name);
}

void dequeue() {
    if (isEmpty()) {
        printf("\nQueue is empty! No customers to serve.\n");
        return;
    }
    printf("\n%s has been served.\n", queue[front]);
    front++;
}

void peek() {
    if (isEmpty()) {
        printf("\nNo customers waiting.\n");
        return 0;
    }
    printf("\nNext customer: %s\n", queue[front]);
}

void display() {
    if (isEmpty()) {
        printf("\nQueue is empty!\n");
        return;
    }
    printf("\nCurrent Queue:\n");
    for (int i = front; i <= rear; i++) {
        printf("%d. %s\n", i - front + 1, queue[i]);
    }
}

int main() {
    int choice;
    char name[30];

    printf("Enter maximum queue size (max %d): ", MAX);
    scanf("%d", &size);

    while (1) {
        printf("\n--- Ticket Booking System ---\n");
        printf("1. Add Customer\n");
        printf("2. Serve Customer\n");
        printf("3. View Next Customer\n");
        printf("4. Display Queue\n");
        printf("5. Exit\n");

        printf("\nEnter your choice: ");
        scanf("%d", &choice);

        switch (choice) {
            case 1:
                printf("\nEnter customer name: ");
                scanf("%s", name);
                enqueue(name);
                break;

            case 2:
                dequeue();
                break;

            case 3:
                peek();
                break;

            case 4:
                display();
                break;

            case 5:
                printf("\nExiting... Thank you!\n");
                exit(0);

            default:
                printf("\nInvalid choice! Try again.\n");
        }
    }
return 0;
}