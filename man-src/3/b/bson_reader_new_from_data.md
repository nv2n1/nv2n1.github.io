---

title: "bson_reader_new_from_data(3)"
name: "bson_reader_new_from_data"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_new_from_data/"
description: "bson_reader_new_from_data – The bson_reader_new_from_data() function shall create a new bson_reader_t using the buffer supplied."
---

<pre><code>bson_reader_t *
bson_reader_new_from_data (const uint8_t *data, size_t length);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>data</b>: A uint8_t.</li> <li><b>length</b>: A size_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_reader_new_from_data() function shall create a new bson_reader_t using the buffer supplied. <b>data</b> is not copied and <i>MUST</i> be valid for the lifetime of the resulting bson_reader_t.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_reader_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
