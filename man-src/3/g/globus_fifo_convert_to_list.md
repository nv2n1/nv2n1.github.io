---

title: "globus_fifo_convert_to_list(3)"
name: "globus_fifo_convert_to_list"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_fifo_convert_to_list/"
description: "globus_fifo – FIFO Queue"
---

<p>globus_fifo – FIFO Queue</p>
<p> <br/> - FIFO Queue Implementation.</p>
 <h2>SYNOPSIS</h2>
<h3>Typedefs</h3><pre><code>typedef struct globus_fifo_s * globus_fifo_t</code></pre><h3>Functions</h3><pre><code>int globus_fifo_init (globus_fifo_t *fifo)
Initialize the fifo structure. void globus_fifo_destroy (globus_fifo_t *fifo)
void globus_fifo_destroy_all (globus_fifo_t *fifo, void(*datum_free)(void *))
int globus_fifo_empty (const globus_fifo_t *fifo)
int globus_fifo_size (const globus_fifo_t *fifo)
int globus_fifo_enqueue (globus_fifo_t *fifo, void *datum)
globus_fifo_t * globus_fifo_copy (const globus_fifo_t *fifo)
void * globus_fifo_peek (globus_fifo_t *fifo)
void * globus_fifo_tail_peek (globus_fifo_t *fifo)
void * globus_fifo_remove (globus_fifo_t *headp, void *datum)
void * globus_fifo_dequeue (globus_fifo_t *fifo)
int globus_fifo_move (globus_fifo_t *fifo_dest, globus_fifo_t *fifo_src)
globus_list_t * globus_fifo_convert_to_list (globus_fifo_t *fifo)</code></pre><h2>Detailed Description</h2>
<p>FIFO Queue Implementation.</p>

 <h2>Typedef Documentation</h2> <h3>typedef struct globus_fifo_s* <b>globus_fifo_t</b></h3>
<p>Data type used in all function calls to manipulate a Globus FIFO</p> <h2>Function Documentation</h2> <h3><b>globus_list_t</b> * globus_fifo_convert_to_list (<b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>Convert the fifo into a list.</p> <h3><b>globus_fifo_t</b> * globus_fifo_copy (const <b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>Make a copy of the fifo. <b>globus_fifo_destroy()</b> must be called the returned pointer to free memory associated with it.</p> <h3>void * globus_fifo_dequeue (<b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>dequeue the element at the front of the queue.</p> <h3>void globus_fifo_destroy (<b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>Destroy the fifo data structure.</p>

<p>This function destroys the memory associate with the fifo data structure. For every call to <b>globus_fifo_init()</b> there must be a corresponding call to <b>globus_fifo_destroy()</b></p> <h3>void globus_fifo_destroy_all (<b>globus_fifo_t</b> * fifo, void(* datum_free )(void *))</h3>
<p>Destroy the fifo data structure.</p>

<p>This function destroys the memory associate with the fifo data structure. It calls datum_free() on behalf of all remaining nodes in the queue. For every call to <b>globus_fifo_init()</b> there must be a corresponding call to <b>globus_fifo_destroy()</b></p> <h3>int globus_fifo_empty (const <b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>This function returns a boolean indicating whether or not the fifo is empty.</p> <h3>int globus_fifo_enqueue (<b>globus_fifo_t</b> * fifo, void * datum) [extern]</h3>
<p>Add data to the back of the queue.</p> <h3>int globus_fifo_init (<b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>Initialize the fifo structure. This function initializes the fifo data structure. The structure must be initialized before it can be used with any other function.</p> <h3>int globus_fifo_move (<b>globus_fifo_t</b> * fifo_dest, <b>globus_fifo_t</b> * fifo_src) [extern]</h3>
<p>Move the queue from fifo_src pointer to fifo_dest pointer.</p> <h3>void * globus_fifo_peek (<b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>get a pointer to the element at the front of the queue.</p> <h3>void * globus_fifo_remove (<b>globus_fifo_t</b> * headp, void * datum) [extern]</h3>
<p>remove datum from anywhere in the queue.</p> <h3>int globus_fifo_size (const <b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>This function returns a integer representing the number of elements in the queue.</p> <h3>void * globus_fifo_tail_peek (<b>globus_fifo_t</b> * fifo) [extern]</h3>
<p>Get a pointer to the element at the back of the queue.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
