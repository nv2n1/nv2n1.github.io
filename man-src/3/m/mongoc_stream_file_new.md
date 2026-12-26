---
title: "mongoc_stream_file_new(3)"
name: "mongoc_stream_file_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_file_new/"
description: "mongoc_stream_file_new – NULL upon failure, otherwise a newly allocated mongoc_stream_file_t that should be freed with mongoc_stream_destroy() when no longer in use."
---

<pre><code>mongoc_stream_t *
mongoc_stream_file_new (int fd);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>fd</b>: A UNIX style file-descriptor.</dd>
</dl><p>Creates a new mongoc_stream_file_t using the file-descriptor provided.</p> <h2>RETURNS</h2>
<p><b>NULL</b> upon failure, otherwise a newly allocated mongoc_stream_file_t that should be freed with mongoc_stream_destroy() when no longer in use.</p>
<p><b>errno</b> is set upon failure.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
