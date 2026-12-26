---

title: "bson_destroy_with_steal(3)"
name: "bson_destroy_with_steal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_destroy_with_steal/"
description: "bson_destroy_with_steal – The bson_destroy_with_steal() function shall destroy a bson_t structure but return the underlying buffer instead of freeing it."
---

<pre><code>uint8_t *
bson_destroy_with_steal (bson_t *bson, bool steal, uint32_t *length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>steal</b>: A bool indicating if the underlying buffer should be stolen.</li> <li><b>length</b>: A location for storing the resulting buffer length.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_destroy_with_steal() function shall destroy a bson_t structure but return the underlying buffer instead of freeing it. If steal is false, this is equivalent to calling bson_destroy(). It is a programming error to call this function on a bson_t that is not a top-level bson_t, such as those initialized with bson_append_document_begin(), bson_append_array_begin(), and bson_writer_begin().</p> <h2>RETURNS</h2>
<p>bson_destroy_with_steal() shall return a buffer containing the contents of the bson_t if <b>steal</b> is non-zero. This should be freed with bson_free() when no longer in use. <b>length</b> will be set to the length of the bson document if non-NULL.</p>
<p><b>See also:</b></p> <pre>bson_steal(), a higher-level function that efficiently transfers the contents of one bson_t to another.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
