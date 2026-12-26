---

title: "bson_mem_set_vtable(3)"
name: "bson_mem_set_vtable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_mem_set_vtable/"
description: "bson_mem_set_vtable – This function shall install a new memory allocator to be used by Libbson."
---

<pre><code>typedef struct _bson_mem_vtable_t {
   void *(*malloc) (size_t num_bytes);
   void *(*calloc) (size_t n_members, size_t num_bytes);
   void *(*realloc) (void *mem, size_t num_bytes);
   void (*free) (void *mem);
   void *(*aligned_alloc) (size_t alignment, size_t num_bytes);
   void *padding[3];
} bson_mem_vtable_t;
void
bson_mem_set_vtable (const bson_mem_vtable_t *vtable);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>vtable</b>: A bson_mem_vtable_t with every non-padding field set.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall install a new memory allocator to be used by Libbson.</p>
<p>For backwards compatibility, if <b>vtable-&gt;aligned_alloc</b> is not set, calls to <b>vtable-&gt;aligned_alloc</b> will use <b>vtable-&gt;malloc</b> instead.</p>
<p><b>Warning:</b></p> <p>This function <i>MUST</i> be called at the beginning of the process. Failure to do so will result in memory being freed by the wrong allocator.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
