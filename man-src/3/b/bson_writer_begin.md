---

title: "bson_writer_begin(3)"
name: "bson_writer_begin"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_writer_begin/"
description: "bson_writer_begin – Begins writing a new document."
---

<pre><code>bool
bson_writer_begin (bson_writer_t *writer, bson_t **bson);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>writer</b>: A bson_writer_t.</li> <li><b>bson</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Begins writing a new document. The caller may use the bson structure to write out a new BSON document. When completed, the caller must call either bson_writer_end() or bson_writer_rollback().</p> <h2>RETURNS</h2>
<p>true if there was space in the underlying buffers to begin the document.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
