---

title: "bson_reader_new_from_file(3)"
name: "bson_reader_new_from_file"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_new_from_file/"
description: "bson_reader_new_from_file – Creates a new bson_reader_t using the file denoted by filename."
---

<pre><code>bson_reader_t *
bson_reader_new_from_file (const char *path, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>path</b>: A filename in the host filename encoding.</li> <li><b>error</b>: A bson_error_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new bson_reader_t using the file denoted by <b>filename</b>.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_reader_t on success, otherwise NULL and error is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
