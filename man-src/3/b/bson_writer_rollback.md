---

title: "bson_writer_rollback(3)"
name: "bson_writer_rollback"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_writer_rollback/"
description: "bson_writer_rollback – Abort the appending of the current bson_t to the memory region managed by writer."
---

<pre><code>void
bson_writer_rollback (bson_writer_t *writer);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>writer</b>: A bson_writer_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Abort the appending of the current bson_t to the memory region managed by <b>writer</b>. This is useful if you detected that you went past a particular memory limit. For example, MongoDB has 48MB message limits.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
