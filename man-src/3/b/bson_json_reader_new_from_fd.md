---

title: "bson_json_reader_new_from_fd(3)"
name: "bson_json_reader_new_from_fd"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_json_reader_new_from_fd/"
description: "bson_json_reader_new_from_fd – Creates a new JSON to BSON converter that will be reading from the file-descriptor fd."
---

<pre><code>bson_json_reader_t *
bson_json_reader_new_from_fd (int fd, bool close_on_destroy);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>fd</b>: An open file-descriptor.</li> <li><b>close_on_destroy</b>: Whether <b>close()</b> should be called on <b>fd</b> when the reader is destroyed.</li>
</ul><h2>DESCRIPTION</h2>
<p>Creates a new JSON to BSON converter that will be reading from the file-descriptor <b>fd</b>.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_json_reader_t that should be freed with bson_json_reader_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
