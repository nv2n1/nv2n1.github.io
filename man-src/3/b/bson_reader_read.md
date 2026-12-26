---

title: "bson_reader_read(3)"
name: "bson_reader_read"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_read/"
description: "bson_reader_read – The bson_reader_read() function shall read the next document from the underlying file-descriptor or buffer."
---

<pre><code>const bson_t *
bson_reader_read (bson_reader_t *reader, bool *reached_eof);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>reader</b>: A bson_reader_t.</li> <li><b>reached_eof</b>: A UNKNOWN.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_reader_read() function shall read the next document from the underlying file-descriptor or buffer.</p>
<p>If there are no further documents or a failure was detected, then NULL is returned.</p>
<p>If we reached the end of the sequence, <b>reached_eof</b> is set to true.</p>
<p>To detect an error, check for NULL and <b>reached_of</b> is false.</p> <h2>RETURNS</h2>
<p>A bson_t that should not be modified or freed.</p> <h2>EXAMPLE</h2> 
<pre>const bson_t *doc;
bool reached_eof = false;
while ((doc = bson_reader_read (reader, &amp;reached_eof))) {
   /* do something */
}
if (!reached_eof) {
   fprintf (stderr, &quot;Failed to read all documents.\n&quot;);
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
