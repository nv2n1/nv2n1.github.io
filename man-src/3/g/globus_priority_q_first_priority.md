---

title: "globus_priority_q_first_priority(3)"
name: "globus_priority_q_first_priority"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_priority_q_first_priority/"
description: "globus_priority_q – Priority Queue"
---

<p>globus_priority_q – Priority Queue</p>
<p> <br/> - Priority Queue.</p>
 <h2>SYNOPSIS</h2>
<h3>Data Structures</h3><p>struct globus_priority_q_s Priority Queue Structure.</p><h3>Typedefs</h3><pre><code>typedef int(* globus_priority_q_cmp_func_t) (void *priority_1, void *priority_2)
Priority Comparison Predicate. typedef struct globus_priority_q_s globus_priority_q_t
Priority Queue Structure.</code></pre><h3>Functions</h3><p>int globus_priority_q_init (globus_priority_q_t *priority_q, globus_priority_q_cmp_func_t cmp_func) Initialize a priority queue. int globus_priority_q_destroy (globus_priority_q_t *priority_q) Destroy a Priority Queue. globus_bool_t globus_priority_q_empty (globus_priority_q_t *priority_q) Priority Queue Empty Predicate. int globus_priority_q_size (globus_priority_q_t *priority_q) Priority Queue Size. int globus_priority_q_enqueue (globus_priority_q_t *priority_q, void *datum, void *priority) Add a Datum to a Priority Queue. void * globus_priority_q_dequeue (globus_priority_q_t *priority_q) Remove a Datum From A Priority Queue. void * globus_priority_q_first (globus_priority_q_t *priority_q) Get the Highest-Priority Datum From a Priority Queue. void * globus_priority_q_first_priority (globus_priority_q_t *priority_q) Get the Highest Priority in Priority Queue. void * globus_priority_q_remove (globus_priority_q_t *priority_q, void *datum) Remove an Arbitrary Datum from a Priority Queue. void * globus_priority_q_modify (globus_priority_q_t *priority_q, void *datum, void *new_priority) Modify the Priority of Datum.</p><h2>Detailed Description</h2>
<p>Priority Queue.</p>
<p>This module defines a priority queue for globus. It is implemented using a binary heap (minheap) and does NOT have a fifo fallback for like priorities. If you need fifo fallback, you should use a compound priority with the primary priority being the 'real' priority and the secondary being a serial number.</p>

<p>To use this priority queue type, define a comparison function of type <b>globus_priority_q_cmp_func_t</b> and pass that to <b>globus_priority_q_init()</b>.</p>

<p>To add and remove items in priority order, use <b>globus_priority_q_enqueue()</b> and <b>globus_priority_q_dequeue()</b> respectively.</p>

<p>To remove a datum ignoring its priority, use <b>globus_priority_q_remove()</b>.</p>

<p>To inspect the first element and its priority, use <b>globus_priority_q_first()</b> and <b>globus_priority_q_first_priority()</b> respectively.</p>

<p>To determine whether a queue is empty or the number of data in it, use <b>globus_priority_q_empty()</b> and <b>globus_priority_q_size()</b>.</p>

<p>To modify the priority of a datum already in the queue, use <b>globus_priority_q_modify()</b>.</p>

<p>When finished with the queue, use <b>globus_priority_q_destroy()</b> to free data associated with the priority queue.</p> <h2>Typedef Documentation</h2> <h3>typedef int(* globus_priority_q_cmp_func_t) (void *priority_1, void *priority_2)</h3>
<p>Priority Comparison Predicate. This type is used to implement comparison of two priorities for inserting items into the priority queue. A function of this type is passed to <b>globus_priority_q_init()</b> to determine how priorities are computed in a newly created priority queue.</p>

<p><b>Parameters</b></p>
<p><i>priority_1</i> First priority to compare
<br/>
<i>priority_2</i> Second priority to compare</p>
<p><b>Return values</b></p>
<p><i>&gt;</i> 0 The priority of priority_1 is less than that of priority_2.
<br/>
<i>&lt;</i> 0 The priority of priority_1 is greater than that of priority_2.
<br/>
<i>=</i> 0 The priorities of priority_1 and priority_2 are the same.</p> <h3>typedef struct <b>globus_priority_q_s</b> <b>globus_priority_q_t</b></h3>
<p>Priority Queue Structure. A pointer to a structure of this type is passed to all functions in the <b>Priority Queue </b> module. It is not intended to be inspected or modified outside of this API.</p> <h2>Function Documentation</h2> <h3>void * globus_priority_q_dequeue (<b>globus_priority_q_t</b> * priority_q)</h3>
<p>Remove a Datum From A Priority Queue. The <b>globus_priority_q_dequeue()</b> function removes the highest-priority datum from the given priority queue and returns it. If the priority_q pointer is NULL or the priority queue is empty, this function returns NULL.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to remove from.</p>
<p><b>Returns</b></p>
<p>This function returns the highest-priority datum from the priority queue.</p> <h3>int globus_priority_q_destroy (<b>globus_priority_q_t</b> * priority_q)</h3>
<p>Destroy a Priority Queue. The <b>globus_priority_q_destroy()</b> function destroys the contents of a priority queue. After this function returns, the structure pointed to by priority_q is invalid and must not be passed to any functions in the <b>Priority Queue </b> module other <b>globus_priority_q_init()</b>.</p>

<p>Note that this function does not call any destructors for the data inserted into the priority queue, so the caller must be sure to either have other references to those data or free them before calling this function.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority_q to destroy.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_FAILURE</i> Failure</p> <h3><b>globus_bool_t</b> globus_priority_q_empty (<b>globus_priority_q_t</b> * priority_q)</h3>
<p>Priority Queue Empty Predicate. The <b>globus_priority_q_empty()</b> function checks the given priority queue to determine if it is empty. It is considered empty if it has been initialized via <b>globus_priority_q_init()</b> and there are no items which have been inserted via <b>globus_priority_q_enqueue()</b> which have not been removed by calling <b>globus_priority_q_remove()</b> or <b>globus_priority_q_dequeue()</b>. If it is empty, this function returns GLOBUS_TRUE; otherwise it returns GLOBUS_FALSE.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to check</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_TRUE</i> The priority queue is empty
<br/>
<i>GLOBUS_FALSE</i> The priority queue is not empty, or the priority queue is invalid</p> <h3>int globus_priority_q_enqueue (<b>globus_priority_q_t</b> * priority_q, void * datum, void * priority)</h3>
<p>Add a Datum to a Priority Queue. The <b>globus_priority_q_enqueue()</b> function inserts a datum into the priority queue based on its priority. When an item is inserted, the pointers to both the datum and the priority are copied into the priority_q data structure, so neither may be freed until the datum is removed from the priority queue, or undefined behavior may occur.</p>

<p>Note that there is no fifo fallback for priorities, so the order of two items with equivalent priorities is not specified relative to each other. To enable fifo fallback, use a compound priority that includes a priority level and a sequence number as the value pointed to by the priority parameter and pass a suitable comparison function to initialize the priority queue.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to insert datum into
<br/>
<i>datum</i> The datum to insert into the queue
<br/>
<i>priority</i> The priority of the datum</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_FAILURE</i> Failure</p> <h3>void * globus_priority_q_first (<b>globus_priority_q_t</b> * priority_q)</h3>
<p>Get the Highest-Priority Datum From a Priority Queue. The <b>globus_priority_q_first()</b> function returns the highest-priority datum from the priority queue pointed to by priority_q. The datum is not removed from the queue; to do that, use <b>globus_priority_q_dequeue()</b> instead. If the priority_q pointer is NULL or the queue is empty, this function returns NULL. The priority queue retains a reference to the returned datum, so the pointer value returned must not freed until the datum is removed from the queue.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to inspect</p>
<p><b>Returns</b></p>
<p>This function returns the highest-priority datum from the priority queue.</p> <h3>void * globus_priority_q_first_priority (<b>globus_priority_q_t</b> * priority_q)</h3>
<p>Get the Highest Priority in Priority Queue. The <b>globus_priority_q_first_priority()</b> function returns the value of highest priority in the priority queue (not the datum associated with that priority). If the priority_q pointer is NULL or empty, this function returns NULL. The priority queue retains a reference to the returned priority, so the pointer value returned must not be freed until the datum associated with it is removed from the queue.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to inspect</p>
<p><b>Returns</b></p>
<p>This function returns the highest priority value in the priority queue.</p> <h3>int globus_priority_q_init (<b>globus_priority_q_t</b> * priority_q, <b>globus_priority_q_cmp_func_t</b> cmp_func)</h3>
<p>Initialize a priority queue. The <b>globus_priority_q_init()</b> function initializes a <b>globus_priority_q_t</b> structure for use with the other functions in the <b>Priority Queue </b> module. If this function returns GLOBUS_SUCCESS, the caller is responsible for deallocating the members of this structure when it is no longer needed by passing it to <b>globus_priority_q_destroy()</b>.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue structure to initialize.
<br/>
<i>cmp_func</i> Pointer to a function which computes the relative relationship between two priorities. See the documentation of <b>globus_priority_q_cmp_func_t</b> for details on how to implement that function.</p>
<p><b>Return values</b></p>
<p><i>GLOBUS_SUCCESS</i> Success
<br/>
<i>GLOBUS_FAILURE</i> Failure</p> <h3>void * globus_priority_q_modify (<b>globus_priority_q_t</b> * priority_q, void * datum, void * new_priority)</h3>
<p>Modify the Priority of Datum. The <b>globus_priority_q_modify()</b> function modifies the priority of the highest-priority instance of datum in the priority queue so that it new_priority. The old priority of the datum is returned. If the priority_q is NULL or the datum is not present, this function returns NULL.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to modify
<br/>
<i>datum</i> Pointer to the datum whose priority is being modified
<br/>
<i>new_priority</i> Pointer to the new priority</p>
<p><b>Returns</b></p>
<p>This function returns the old priority of datum.</p> <h3>void * globus_priority_q_remove (<b>globus_priority_q_t</b> * priority_q, void * datum)</h3>
<p>Remove an Arbitrary Datum from a Priority Queue. The <b>globus_priority_q_remove()</b> function removes the highest-priority instance of the specified datum from the priority queue and returns the datum if it is found. If the priority_q is NULL or the datum is not found, this function returns NULL.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to modify
<br/>
<i>datum</i> Pointer to the datum to search for.</p>
<p><b>Returns</b></p>
<p>This function returns datum if it was present in the priority queue</p> <h3>int globus_priority_q_size (<b>globus_priority_q_t</b> * priority_q)</h3>
<p>Priority Queue Size. The <b>globus_priority_q_size()</b> function returns the size of the priority queue, that is, the number of elements that are currently enqueued in it. The special value GLOBUS_FAILURE is returned if a null pointer is passed to this function.</p>

<p><b>Parameters</b></p>
<p><i>priority_q</i> Pointer to the priority queue to check</p>
<p><b>Returns</b></p>
<p>This function returns the number of elements in the queue, or GLOBUS_FAILURE if the priority_q pointer is invalid.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
