---

title: "bson_iter_array(3)"
name: "bson_iter_array"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_array/"
description: "bson_iter_array – The bson_iter_array() function shall retrieve the raw buffer of a sub-array from iter."
---

<pre><code>#define BSON_ITER_HOLDS_ARRAY(iter) (bson_iter_type ((iter)) == BSON_TYPE_ARRAY)
void
bson_iter_array (const bson_iter_t *iter,
                 uint32_t *array_len,
                 const uint8_t **array);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>array_len</b>: A location for the buffer length.</li> <li><b>array</b>: A location for the immutable buffer.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_array()</b> function shall retrieve the raw buffer of a sub-array from <b>iter</b>. <b>iter</b> <i>MUST</i> be on an element that is of type BSON_TYPE_ARRAY. This can be verified with bson_iter_type() or the <b>BSON_ITER_HOLDS_ARRAY()</b> macro.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
