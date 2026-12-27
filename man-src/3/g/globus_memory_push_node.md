---

title: "globus_memory_push_node(3)"
name: "globus_memory_push_node"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_memory_push_node/"
description: "globus_memory – Memory Pool"
---

<p>globus_memory – Memory Pool</p>
<p> <br/> - Memory Pool.</p>
 <h2>SYNOPSIS</h2>
<h3>Functions</h3><p>globus_bool_t globus_memory_init (globus_memory_t *mem_info, int node_size, int node_count) Initialize memory pool. void * globus_memory_pop_node (globus_memory_t *mem_info) Retrieve a memory item from a pool. globus_bool_t globus_memory_push_node (globus_memory_t *mem_info, void *buffer) Return a memory item to the pool. globus_bool_t globus_memory_destroy (globus_memory_t *mem_info) Destroy a memory pool.</p><h2>Detailed Description</h2>
<p>Memory Pool.</p>
<p>The globus_memory abstraction implements a memory management pool for groups of same-sized data items.</p> <h2>Function Documentation</h2> <h3><b>globus_bool_t</b> globus_memory_destroy (globus_memory_t * mem_info)</h3>
<p>Destroy a memory pool. Free all the memory associated with the memory management structure. For every call to <b>globus_memory_init()</b> there should be a call to <b>globus_memory_destroy()</b> or else memory will leak.</p> <h3><b>globus_bool_t</b> globus_memory_init (globus_memory_t * mem_info, int node_size, int node_count)</h3>
<p>Initialize memory pool. Initialize the globus memory management structure.</p>

<p>Before using any functions associate with a memory structure this function must be called.</p>

<p><b>Parameters</b></p>
<p><i>mem_info</i> The memory management datatype
<br/>
<i>node_size</i> The size of the memory to allocated with each pop.
<br/>
<i>node_count</i> The initial number of nodes allocated with the memory management structure. If it is exceeded more will be allocated.</p> <h3>void * globus_memory_pop_node (globus_memory_t * mem_info)</h3>
<p>Retrieve a memory item from a pool. Pop a chunk of memory out of the memory management structure. Similar to malloc(). When no longer using this item, return it to the pool via <b>globus_memory_push_node()</b>.</p> <h3><b>globus_bool_t</b> globus_memory_push_node (globus_memory_t * mem_info, void * buffer)</h3>
<p>Return a memory item to the pool. Push a chunk of memory back into the memory management structure. Similar to free().</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
