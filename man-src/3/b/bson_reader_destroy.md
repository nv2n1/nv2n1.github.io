---

title: "bson_reader_destroy(3)"
name: "bson_reader_destroy"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_destroy/"
description: "bson_reader_destroy – Destroys and releases all resources associated with reader."
---

<pre><code>void
bson_reader_destroy (bson_reader_t *reader);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>reader</b>: A bson_reader_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Destroys and releases all resources associated with <b>reader</b>. Does nothing if <b>reader</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
