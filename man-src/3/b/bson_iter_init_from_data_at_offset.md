---
title: "bson_iter_init_from_data_at_offset(3)"
name: "bson_iter_init_from_data_at_offset"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_init_from_data_at_offset/"
description: "bson_iter_init_from_data_at_offset – Creates a bson_iter_t and starts iteration on a field at the offset."
---

<pre><code>bool
bson_iter_init_from_data_at_offset (bson_iter_t *iter,
                                    const uint8_t *data,
                                    size_t length,
                                    uint32_t offset,
                                    uint32_t keylen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>data</b>: A buffer to initialize with. This is not validated.</li> <li><b>length</b>: The length of <b>data</b> in bytes. This is not validated.</li> <li><b>offset</b>: The offset of the field to start iterating. This is not validated. This should be an offset previously obtained from bson_iter_offset().</li> <li><b>keylen</b>: The string length of the key of the field to start iterating. This is not validated. This should be a length previously obtained from bson_iter_key_len().</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a bson_iter_t and starts iteration on a field at the offset.</p>
<p>bson_iter_init_from_data_at_offset() is useful for situations where the progress of a bson_iter_t must be saved and restored without relying on the bson_iter_t data layout. Saving the progress could be accomplished by:</p> <ul> <li>Saving the current field's key length with bson_iter_key_len()</li> <li>Saving the current offset with bson_iter_offset()</li> <li>Saving the data pointer of the iterated bson_t with bson_get_data()</li> <li>Saving the data length of the iterated bson_t with the <b>len</b> struct field</li>
</ul><p>Then later, these saved values can be passed to bson_iter_init_from_data_at_offset() to reconstruct the bson_iter_t in constant time.</p> <h2>RETURNS</h2>
<p>Returns true if the iter was successfully initialized.</p>
<p><b>See also:</b></p> <pre>bson_iter_key_len()</pre>

<pre>bson_iter_offset()</pre>

<pre>bson_get_data()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
