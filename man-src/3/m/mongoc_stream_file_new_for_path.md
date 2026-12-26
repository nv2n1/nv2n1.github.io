---
title: "mongoc_stream_file_new_for_path(3)"
name: "mongoc_stream_file_new_for_path"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_file_new_for_path/"
description: "mongoc_stream_file_new_for_path – NULL on failure, otherwise a newly allocated mongoc_stream_file_t that should be freed with mongoc_stream_destroy() when no longer in use."
---

<pre><code>mongoc_stream_t *
mongoc_stream_file_new_for_path (const char *path,
                                 int flags,
                                 int mode);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>path</b>: The path of the target file.</li> <li><b>flags</b>: Flags to be passed to <b>open()</b>.</li> <li><b>mode</b>: An optional mode to be passed to <b>open()</b> when creating a file.</li>
</ul><p>This function shall create a new mongoc_stream_file_t after opening the underlying file with <b>open()</b> or the platform equivalent.</p> <h2>RETURNS</h2>
<p><b>NULL</b> on failure, otherwise a newly allocated mongoc_stream_file_t that should be freed with mongoc_stream_destroy() when no longer in use.</p>
<p><b>errno</b> is set upon failure.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
