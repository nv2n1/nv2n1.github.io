---

title: "bson_reader_new_from_handle(3)"
name: "bson_reader_new_from_handle"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reader_new_from_handle/"
description: "bson_reader_new_from_handle – This function allows for a pluggable data stream for the reader."
---

<pre><code>bson_reader_t *
bson_reader_new_from_handle (void *handle,
                             bson_reader_read_func_t rf,
                             bson_reader_destroy_func_t df);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>handle</b>: A user-provided pointer or NULL.</li> <li><b>rf</b>: A bson_reader_read_func_t.</li> <li><b>df</b>: A bson_reader_destroy_func_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function allows for a pluggable data stream for the reader. This can be used to read from sockets, files, memory, or other arbitrary sources.</p> <h2>RETURNS</h2>
<p>A newly allocated bson_reader_t if successful; otherwise NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
