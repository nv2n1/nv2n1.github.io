---

title: "bson_writer_new(3)"
name: "bson_writer_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_writer_new/"
description: "bson_writer_new – Creates a new instance of bson_writer_t using the buffer, length, offset, and _realloc()_ function supplied."
---

<pre><code>bson_writer_t *
bson_writer_new (uint8_t **buf,
                 size_t *buflen,
                 size_t offset,
                 bson_realloc_func realloc_func,
                 void *realloc_func_ctx);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>buf</b>: A uint8_t.</li> <li><b>buflen</b>: A size_t.</li> <li><b>offset</b>: A size_t.</li> <li><b>realloc_func</b>: A bson_realloc_func.</li> <li><b>realloc_func_ctx</b>: A bson_realloc_func.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new instance of bson_writer_t using the <b>buffer</b>, <b>length</b>, <b>offset</b>, and _realloc()_ function supplied.</p>
<p>The caller is expected to clean up the structure when finished using bson_writer_destroy().</p> <h2>RETURNS</h2>
<p>A newly allocated bson_writer_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
