"""
consumer.py
----------------
This file contains the logic for a Consumer that continuously reads messages
from the queue and processes them.

The Consumer runs forever, just like a streaming system.
"""

import time
from queue import Queue

class Consumer:
    def __init__(self, q):
        """
        PARAMETERS:
        - q : the shared queue (simulated topic)

        TODO:
        - Store the queue.
        - Initialize any state variables you may want later,
          e.g. a running total for stateful computations.
        """
        self.q = q
        self.running_total = 0.0  
        

    def start(self):
        """
        Main loop of the consumer.

        TODO:
        - Continuously call q.get() to receive events.
        - Print the event received.
        - Pass it to the process() function.
        """
        while True:
           # print(self.q.get())
            #self.process(self.q.get())
#now I want to only get one event : amount from the queue and process it
            line = self.q.get()  
            print(f"Consumed: {line}")
            self.process(line)

    def process(self, event):
        """
        TODO:
        - Simulate some processing time using time.sleep().
        - Transform fields (e.g., convert amount to float).
        - Implement optional filtering conditions.
        - Update any state (example: running total).
        """
        time.sleep(0.5)
        fields = event.split(',')
        if fields[2] == 'amount':
            return
        amount = float(fields[2]) 
        self.running_total += amount
        print(f"Running total: {self.running_total}")

        
   

# Debugging test

if __name__ == "__main__":
    """
    Run this alone to see consumer behavior.

    Note: It will block waiting for messages since no producer is running.
    """
    q = Queue()
    consumer = Consumer(q)
    consumer.start()
#fichier producer "
# consumer=waits for queue to be filled (nd since consumer if emty so its going to wait so to test it we should fill the queue first)
# pipleine.py : fichier that gathers both files (work in parallel) using threading
# we can add : aggreagation , calcule (like manipluating timings, sums, averages), it invloves theb data that is entering queue ,we can manipulate 
# 
# "