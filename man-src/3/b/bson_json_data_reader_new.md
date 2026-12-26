---

title: "bson_json_data_reader_new(3)"
name: "bson_json_data_reader_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_data_reader_new/"
description: "bson_json_data_reader_new – Creates a new streaming JSON reader that will convert JSON documents to BSON."
---

<pre><code>bson_json_reader_t *
bson_json_data_reader_new (bool allow_multiple, size_t size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>allow_multiple</b>: Unused.</li> <li><b>size</b>: A requested buffer size.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new streaming JSON reader that will convert JSON documents to BSON.</p>
<p>The <b>allow_multiple</b> parameter is unused.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_json_reader_t that should be freed with bson_json_reader_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
