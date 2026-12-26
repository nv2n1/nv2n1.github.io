---
title: "mongoc_stream_read(3)"
name: "mongoc_stream_read"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_read/"
description: "mongoc_stream_read – The mongoc_stream_read() function returns the number of bytes read on success."
---

<pre><code>ssize_t
mongoc_stream_read (mongoc_stream_t *stream,
                    void *buf,
                    size_t count,
                    size_t min_bytes,
                    int32_t timeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_stream_t.</li> <li><b>buf</b>: The buffer to read into.</li> <li><b>count</b>: The number of bytes to read.</li> <li><b>min_bytes</b>: The minimum number of bytes to read, or else indicate failure.</li> <li><b>timeout_msec</b>: The number of milliseconds to wait before failure, a timeout of 0 will not block. If negative, use the default timeout.</li>
</ul><p>The mongoc_stream_read() function shall perform a read from a mongoc_stream_t. It's modeled on the API and semantics of <b>read()</b>, though the parameters map only loosely.</p>
<p><b>Warning:</b></p> <p>The &quot;default timeout&quot; indicated by a negative value is both unspecified and unrelated to the documented default values for <b>*TimeoutMS</b> URI options. To specify a default timeout value for a <b>*TimeoutMS</b> URI option, use the <b>MONGOC_DEFAULT_*</b> constants defined in <b>mongoc-client.h</b>.</p><h2>RETURNS</h2>
<p>The mongoc_stream_read() function returns the number of bytes read on success. It returns <b>&gt;= 0</b> and <b>&lt; min_bytes</b> when end-of-file is encountered and <b>-1</b> on failure. <b>errno</b> is set upon failure.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_readv()</pre>

<pre>mongoc_stream_write()</pre>

<pre>mongoc_stream_writev()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
