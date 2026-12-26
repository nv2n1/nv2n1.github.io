---

title: "bson_iter_binary(3)"
name: "bson_iter_binary"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_binary/"
description: "bson_iter_binary – This function shall return the binary data of a BSON_TYPE_BINARY element."
---

<pre><code>#define BSON_ITER_HOLDS_BINARY(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_BINARY)
void
bson_iter_binary (const bson_iter_t *iter,
                  bson_subtype_t *subtype,
                  uint32_t *binary_len,
                  const uint8_t **binary);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>subtype</b>: A location for a bson_subtype_t or NULL.</li> <li><b>binary_len</b>: A location for the length of <b>binary</b>.</li> <li><b>binary</b>: A location for a pointer to the immutable buffer.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function shall return the binary data of a BSON_TYPE_BINARY element. It is a programming error to call this function on a field that is not of type BSON_TYPE_BINARY. You can check this with the BSON_ITER_HOLDS_BINARY() macro or bson_iter_type().</p>
<p>The buffer that <b>binary</b> points to is only valid until the iterator's bson_t is modified or freed.</p>
<p><b>See also:</b></p> <pre>bson_iter_binary_equal()
bson_iter_binary_subtype()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
