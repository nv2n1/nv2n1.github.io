---

title: "bson_reader_read_func_t(3)"
name: "bson_reader_read_func_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_read_func_t/"
description: "bson_reader_read_func_t – A callback function that will be called by bson_reader_t to read the next chunk of data from the underlying opaque file descriptor."
---

<pre><code>typedef ssize_t (*bson_reader_read_func_t) (void *handle,
                                            void *buf,
                                            size_t count);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>handle</b>: The handle to read from.</li> <li><b>buf</b>: The buffer to read into.</li> <li><b>count</b>: The number of bytes to read.</li>
</ul><h2>DESCRIPTION</h2>
<p>A callback function that will be called by bson_reader_t to read the next chunk of data from the underlying opaque file descriptor.</p>
<p>This function is meant to operate similar to the <b><a href="/docs/linux/man/2-read/">read</a>(2)</b> function as part of libc on UNIX-like systems.</p> <h2>RETURNS</h2>
<p>0 for end of stream.</p>
<p>-1 for a failure on read.</p>
<p>A value greater than zero for the number of bytes read into <b>buf</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
