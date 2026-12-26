---

title: "bson_writer_destroy(3)"
name: "bson_writer_destroy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_writer_destroy/"
description: "bson_writer_destroy – Cleanup after writer and release any allocated memory."
---

<pre><code>void
bson_writer_destroy (bson_writer_t *writer);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>writer</b>: A bson_writer_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Cleanup after <b>writer</b> and release any allocated memory. Does nothing if <b>writer</b> is NULL. Note that the buffer supplied to bson_writer_new() is <i>NOT</i> freed from this method. The caller is responsible for that.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
