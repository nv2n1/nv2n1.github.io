---

title: "bson_free(3)"
name: "bson_free"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_free/"
description: "bson_free – This function shall free the memory supplied by mem."
---

<pre><code>void
bson_free (void *mem);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>mem</b>: A memory region.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall free the memory supplied by <b>mem</b>. This should be used by functions that require you free the result with <b>bson_free()</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
