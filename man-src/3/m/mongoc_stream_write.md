---
title: "mongoc_stream_write(3)"
name: "mongoc_stream_write"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_write/"
description: "mongoc_stream_write – The mongoc_stream_write() function returns the number of bytes written on success."
---

<pre><code>ssize_t
mongoc_stream_write (mongoc_stream_t *stream,
                     void *buf,
                     size_t count,
                     int32_t timeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_stream_t.</li> <li><b>buf</b>: The buffer to write.</li> <li><b>count</b>: The number of bytes to write.</li> <li><b>timeout_msec</b>: The number of milliseconds to wait before failure, a timeout of 0 will not block. If negative, use the default timeout.</li>
</ul><p>The mongoc_stream_write() function shall perform a write to a mongoc_stream_t. It's modeled on the API and semantics of <b>write()</b>, though the parameters map only loosely.</p>
<p><b>Warning:</b></p> <p>The &quot;default timeout&quot; indicated by a negative value is both unspecified and unrelated to the documented default values for <b>*TimeoutMS</b> URI options. To specify a default timeout value for a <b>*TimeoutMS</b> URI option, use the <b>MONGOC_DEFAULT_*</b> constants defined in <b>mongoc-client.h</b>.</p><h2>RETURNS</h2>
<p>The mongoc_stream_write() function returns the number of bytes written on success. It returns <b>-1</b> and sets <b>errno</b> upon failure.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_read()</pre>

<pre>mongoc_stream_readv()</pre>

<pre>mongoc_stream_writev()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
