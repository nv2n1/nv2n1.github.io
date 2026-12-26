---

title: "bson_json_reader_read(3)"
name: "bson_json_reader_read"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_reader_read/"
description: "bson_json_reader_read – Reads the next BSON document from the underlying JSON source."
---

<pre><code>int
bson_json_reader_read (bson_json_reader_t *reader,
                       bson_t *bson,
                       bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>reader</b>: A bson_json_reader_t.</li> <li><b>bson</b>: A bson_t.</li> <li><b>error</b>: A bson_error_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Reads the next BSON document from the underlying JSON source.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>1 if successful and data was read. 0 if successful and no data was read. -1 if there was an error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
