---

title: "bson_new_from_data(3)"
name: "bson_new_from_data"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_new_from_data/"
description: "bson_new_from_data – The bson_new_from_data() function shall create a new bson_t on the heap and copy the contents of data."
---

<pre><code>bson_t *
bson_new_from_data (const uint8_t *data, size_t length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>data</b>: A BSON encoded document buffer.</li> <li><b>length</b>: The length of <b>data</b> in bytes.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_new_from_data() function shall create a new bson_t on the heap and copy the contents of <b>data</b>. This may be helpful when working with language bindings but is generally expected to be slower.</p>
<p>It is an error if <b>length</b> does not match the length embedded in the first four bytes of the BSON data in <b>data</b>.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_t if successful, otherwise NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
