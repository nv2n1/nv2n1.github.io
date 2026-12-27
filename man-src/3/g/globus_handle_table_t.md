---

title: "globus_handle_table_t(3)"
name: "globus_handle_table_t"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_handle_table_t/"
description: "globus_handle_table.h – Handle Table for Reference Counting Data."
---

<p>globus_handle_table.h – Handle Table for Reference Counting Data.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include 'globus_types.h'</code></pre><h3>Macros</h3><pre><code>#define GLOBUS_NULL_HANDLE</code></pre><h3>Typedefs</h3><pre><code>typedef struct globus_l_handle_table_s * globus_handle_table_t
Handle table abstract type. typedef int globus_handle_t
Handle abstract type. typedef void(* globus_handle_destructor_t) (void *datum)
Handle datum destructor.</code></pre><h3>Functions</h3><p>int globus_handle_table_init (globus_handle_table_t *handle_table, globus_handle_destructor_t destructor) int globus_handle_table_destroy (globus_handle_table_t *handle_table) Destroy a handle table. globus_handle_t globus_handle_table_insert (globus_handle_table_t *handle_table, void *datum, int initial_refs) globus_bool_t globus_handle_table_increment_reference (globus_handle_table_t *handle_table, globus_handle_t handle) Add a reference to a handle table entry. globus_bool_t globus_handle_table_increment_reference_by (globus_handle_table_t *handle_table, globus_handle_t handle, unsigned int inc) Increment the reference count for handle. globus_bool_t globus_handle_table_decrement_reference (globus_handle_table_t *handle_table, globus_handle_t handle) Remove a reference to a handle. void * globus_handle_table_lookup (globus_handle_table_t *handle_table, globus_handle_t handle) Resolve a handle its datum.</p><h2>Detailed Description</h2>
<p>Handle Table for Reference Counting Data.</p>

 <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
