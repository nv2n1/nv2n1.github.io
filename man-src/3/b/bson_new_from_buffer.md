---

title: "bson_new_from_buffer(3)"
name: "bson_new_from_buffer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_new_from_buffer/"
description: "bson_new_from_buffer – Creates a new bson_t using the data provided."
---

<pre><code>bson_t *
bson_new_from_buffer (uint8_t **buf,
                      size_t *buf_len,
                      bson_realloc_func realloc_func,
                      void *realloc_func_ctx);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>buf</b>: An out-pointer to a buffer containing a serialized BSON document, or to NULL.</li> <li><b>buf_len</b>: An out-pointer to the length of the buffer in bytes.</li> <li><b>realloc_func</b>: Optional bson_realloc_func for reallocating the buffer.</li> <li><b>realloc_func_ctx</b>: Optional pointer that will be passed as <b>ctx</b> to <b>realloc_func</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new bson_t using the data provided.</p>
<p>The <b>realloc_func</b>, if provided, is called to resize <b>buf</b> if the document is later expanded, for example by a call to one of the <b>bson_append</b> functions.</p>
<p>If <b>*buf</b> is initially NULL then it is allocated, using <b>realloc_func</b> or the default allocator, and initialized with an empty BSON document, and <b>*buf_len</b> is set to 5, the size of an empty document.</p>
<p>If <b>*buf</b> is initially non-NULL, <b>*buf_len</b> must be at least as large as the embedded length in the first four bytes of the BSON data in <b>*buf</b>, but may exceed it. Remaining buffer capacity may be used to later grow the BSON document.</p> <h2>RETURNS</h2>
<p>A newly-allocated bson_t on success, or NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
