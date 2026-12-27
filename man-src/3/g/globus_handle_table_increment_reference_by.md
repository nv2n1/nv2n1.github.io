---

title: "globus_handle_table_increment_reference_by(3)"
name: "globus_handle_table_increment_reference_by"
section: "3"
letter: "g"
url: "/docs/linux/man/3-globus_handle_table_increment_reference_by/"
description: "globus_handle_table – Handle Table for Reference Counting Data"
---

<p>globus_handle_table – Handle Table for Reference Counting Data</p>
<p> <br/> - Handle Table for Reference Counting Data.</p>
 <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define GLOBUS_NULL_HANDLE</code></pre><h3>Typedefs</h3><pre><code>typedef struct globus_l_handle_table_s * globus_handle_table_t
Handle table abstract type. typedef int globus_handle_t
Handle abstract type. typedef void(* globus_handle_destructor_t) (void *datum)
Handle datum destructor.</code></pre><h3>Functions</h3><p>int globus_handle_table_init (globus_handle_table_t *handle_table, globus_handle_destructor_t destructor) int globus_handle_table_destroy (globus_handle_table_t *handle_table) Destroy a handle table. globus_handle_t globus_handle_table_insert (globus_handle_table_t *handle_table, void *value, int initial_refs) globus_bool_t globus_handle_table_increment_reference_by (globus_handle_table_t *handle_table, globus_handle_t handle, unsigned int inc) Increment the reference count for handle. globus_bool_t globus_handle_table_decrement_reference (globus_handle_table_t *handle_table, globus_handle_t handle) Remove a reference to a handle. globus_bool_t globus_handle_table_increment_reference (globus_handle_table_t *handle_table, globus_handle_t handle) Add a reference to a handle table entry. void * globus_handle_table_lookup (globus_handle_table_t *handle_table, globus_handle_t handle) Resolve a handle its datum.</p><h2>Detailed Description</h2>
<p>Handle Table for Reference Counting Data.</p>
<p>The <b>globus_handle_table_t</b> abstraction provides a reference-counting handle table to automatically free data when there are no more references to it. Each datum in the <b>globus_handle_table_t</b> container has a count associated with it which may be incremented and decremented in single steps or by an increment. While a handle has any references to it, the <b>globus_handle_table_lookup()</b> will return the datum associated with the handle, otherwise it will return NULL. The value of a <b>globus_handle_t</b> is not reused until INT_MAX data have been inserted into the handle table.</p> <h2>Macro Definition Documentation</h2> <h3>#define GLOBUS_NULL_HANDLE</h3>
<p>Invalid handle value</p> <h2>Typedef Documentation</h2> <h3>typedef void(* globus_handle_destructor_t) (void *datum)</h3>
<p>Handle datum destructor.</p>
<p><b>Parameters</b></p>
<p><i>datum</i> Datum to destroy</p> <h2>Function Documentation</h2> <h3><b>globus_bool_t</b> globus_handle_table_decrement_reference (<b>globus_handle_table_t</b> * handle_table, <b>globus_handle_t</b> handle)</h3>
<p>Remove a reference to a handle. Remove a reference to a handle table entry, calling its destructor if no more references exist for the handle.</p>

<p><b>Parameters</b></p>
<p><i>handle_table</i> The table that the handle was created in.
<br/>
<i>handle</i>
<br/> The handle to a datum to decrement the reference count for.</p>
<p><b>Returns</b></p>
<p>The <b>globus_handle_table_decrement_reference()</b> function returns a boolean value indicating whether the handle still references a valid datum.</p> <h3>int globus_handle_table_destroy (<b>globus_handle_table_t</b> * handle_table)</h3>
<p>Destroy a handle table. Destroy a handle table and call the destructor for all objects associated with it.</p>
<p><b>Parameters</b></p>
<p><i>handle_table</i> Pointer to the handle table to destroy</p> <h3><b>globus_bool_t</b> globus_handle_table_increment_reference (<b>globus_handle_table_t</b> * handle_table, <b>globus_handle_t</b> handle)</h3>
<p>Add a reference to a handle table entry.</p>
<p><b>Parameters</b></p>
<p><i>handle_table</i> The table that the handle was created in.
<br/>
<i>handle</i>
<br/> The handle to a datum to increment the reference count for.</p>
<p><b>Returns</b></p>
<p>The <b>globus_handle_table_increment_reference()</b> function returns a boolean value indicating whether the handle still references a valid datum.</p> <h3><b>globus_bool_t</b> globus_handle_table_increment_reference_by (<b>globus_handle_table_t</b> * handle_table, <b>globus_handle_t</b> handle, unsigned int inc)</h3>
<p>Increment the reference count for handle.</p>
<p><b>Parameters</b></p>
<p><i>handle_table</i> The table that the handle was created in.
<br/>
<i>handle</i>
<br/> The handle to a datum to increment the reference count for.
<br/>
<i>inc</i> The number of references to add the handle.</p>
<p><b>Returns</b></p>
<p>The <b>globus_handle_table_increment_reference_by()</b> function returns a boolean value indicating whether the handle still references a valid datum.</p> <h3>int globus_handle_table_init (<b>globus_handle_table_t</b> * handle_table, <b>globus_handle_destructor_t</b> destructor)</h3>
<p>Initialize a table of unique reference counted handles.</p>

<p><b>Parameters</b></p>
<p><i>handle_table</i> the table of unique handles we want to use.
<br/>
<i>destructor</i> Function to call to free the data associated with a handle when the handle's reference count reaches 0 or the handle table is destroyed.</p> <h3><b>globus_handle_t</b> globus_handle_table_insert (<b>globus_handle_table_t</b> * handle_table, void * value, int initial_refs)</h3>
<p>Insert a datum into a handle table</p>

<p>Insert a value into the handle table, and return a unique handle to it.</p>

<p><b>Parameters</b></p>
<p><i>handle_table</i> Handle table to add the value to
<br/>
<i>value</i> The value to insert into the table
<br/>
<i>initial_refs</i> The initial reference count of this value in the table</p>
<p><b>Returns</b></p>
<p>The <b>globus_handle_table_insert()</b> function returns a unique handle to value.</p> <h3>void * globus_handle_table_lookup (<b>globus_handle_table_t</b> * handle_table, <b>globus_handle_t</b> handle)</h3>
<p>Resolve a handle its datum.</p>
<p><b>Parameters</b></p>
<p><i>handle_table</i> The table that the handle was created in.
<br/>
<i>handle</i>
<br/> The handle to a datum to resolve</p>
<p><b>Returns</b></p>
<p>The <b>globus_handle_table_lookup()</b> function returns the datum associated with the handle in the handle table, or NULL if the handle does not reference valid data.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for globus_common from the source code.</p>
