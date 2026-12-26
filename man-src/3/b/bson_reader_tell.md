---

title: "bson_reader_tell(3)"
name: "bson_reader_tell"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_tell/"
description: "bson_reader_tell – Tells the current position within the underlying stream."
---

<pre><code>off_t
bson_reader_tell (bson_reader_t *reader);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>reader</b>: A bson_reader_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Tells the current position within the underlying stream.</p> <h2>RETURNS</h2>
<p>-1 on failure, otherwise the offset within the underlying stream.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
