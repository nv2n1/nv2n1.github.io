---

title: "bson_reader_set_read_func(3)"
name: "bson_reader_set_read_func"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_set_read_func/"
description: "bson_reader_set_read_func – Sets the function to read more data from the underlying stream in a custom bson_reader_t."
---

<pre><code>void
bson_reader_set_read_func (bson_reader_t *reader, bson_reader_read_func_t func);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>reader</b>: A bson_reader_t.</li> <li><b>func</b>: A bson_reader_read_func_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the function to read more data from the underlying stream in a custom bson_reader_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
