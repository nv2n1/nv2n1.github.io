---

title: "bson_mem_restore_vtable(3)"
name: "bson_mem_restore_vtable"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_mem_restore_vtable/"
description: "bson_mem_restore_vtable – This function shall restore the default memory allocator to be used by Libbson."
---

<pre><code>void
bson_mem_restore_vtable (void);</code></pre><h2>DESCRIPTION</h2>
<p>This function shall restore the default memory allocator to be used by Libbson.</p>
<p><b>Warning:</b></p> <p>This function <i>MUST</i> be called at the end of the process. Failure to do so will result in memory being freed by the wrong allocator.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
