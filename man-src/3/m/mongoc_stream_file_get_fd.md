---
title: "mongoc_stream_file_get_fd(3)"
name: "mongoc_stream_file_get_fd"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_file_get_fd/"
description: "mongoc_stream_file_get_fd – A file-descriptor that should not be modified by the caller."
---

<pre><code>int
mongoc_stream_file_get_fd (mongoc_stream_file_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_file_t.</dd>
</dl><p>This function shall return the underlying file-descriptor of a mongoc_stream_file_t.</p>
<p><b>Warning:</b></p> <p>Performing operations on the underlying file-descriptor may not be safe if used in conjunction with buffering. Avoid reading or writing from this file-descriptor.</p><h2>RETURNS</h2>
<p>A file-descriptor that should not be modified by the caller.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
