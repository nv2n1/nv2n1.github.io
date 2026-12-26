---

title: "bson_json_reader_new(3)"
name: "bson_json_reader_new"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_reader_new/"
description: "bson_json_reader_new – Creates a new bson_json_reader_t that can read from an arbitrary data source in a streaming fashion."
---

<pre><code>bson_json_reader_t *
bson_json_reader_new (void *data,
                      bson_json_reader_cb cb,
                      bson_json_destroy_cb dcb,
                      bool allow_multiple,
                      size_t buf_size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>data</b>: A user-defined pointer.</li> <li><b>cb</b>: A bson_json_reader_cb.</li> <li><b>dcb</b>: A bson_json_destroy_cb.</li> <li><b>allow_multiple</b>: Unused.</li> <li><b>buf_size</b>: A size_t containing the requested internal buffer size.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new bson_json_reader_t that can read from an arbitrary data source in a streaming fashion.</p>
<p>The <b>allow_multiple</b> parameter is unused.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_json_reader_t that should be freed with bson_json_reader_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
