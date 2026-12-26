---

title: "bson_reader_new_from_fd(3)"
name: "bson_reader_new_from_fd"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_new_from_fd/"
description: "bson_reader_new_from_fd – The bson_reader_new_from_fd() function shall create a new bson_reader_t that will read from the provided file-descriptor."
---

<pre><code>bson_reader_t *
bson_reader_new_from_fd (int fd, bool close_on_destroy);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>fd</b>: A valid file-descriptor.</li> <li><b>close_on_destroy</b>: Whether <b>close()</b> should be called on <b>fd</b> when the reader is destroyed.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_reader_new_from_fd() function shall create a new bson_reader_t that will read from the provided file-descriptor.</p>
<p>fd <i>MUST</i> be in blocking mode.</p>
<p>If <b>close_fd</b> is true, then <b>fd</b> will be closed when the bson_reader_t is destroyed with bson_reader_destroy().</p> <h2>RETURNS</h2>
<p>A newly allocated bson_reader_t that should be freed with bson_reader_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
