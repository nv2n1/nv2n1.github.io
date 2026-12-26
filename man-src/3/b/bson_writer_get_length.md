---

title: "bson_writer_get_length(3)"
name: "bson_writer_get_length"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_writer_get_length/"
description: "bson_writer_get_length – Fetches the current length of the content written by the buffer (including the initial offset)."
---

<pre><code>size_t
bson_writer_get_length (bson_writer_t *writer);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>writer</b>: A bson_writer_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the current length of the content written by the buffer (including the initial offset). This includes a partly written document currently being written.</p>
<p>This is useful if you want to check to see if you've passed a given memory boundary that cannot be sent in a packet. See bson_writer_rollback() to abort the current document being written.</p> <h2>RETURNS</h2>
<p>The length of the underlying buffer.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
