---

title: "bson_json_reader_new_from_file(3)"
name: "bson_json_reader_new_from_file"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_reader_new_from_file/"
description: "bson_json_reader_new_from_file – Creates a new bson_json_reader_t using the underlying file found at filename."
---

<pre><code>bson_json_reader_t *
bson_json_reader_new_from_file (const char *filename, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>filename</b>: A file-name in the system file-name encoding.</li> <li><b>error</b>: A bson_error_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new bson_json_reader_t using the underlying file found at <b>filename</b>.</p> <h2>ERRORS</h2>
<p>Errors are propagated via <b>error</b>.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_json_reader_t if successful, otherwise NULL and error is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
