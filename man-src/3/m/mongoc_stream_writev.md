---
title: "mongoc_stream_writev(3)"
name: "mongoc_stream_writev"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_writev/"
description: "mongoc_stream_writev – The number of bytes written on success, or -1 upon failure and errno is set."
---

<pre><code>ssize_t
mongoc_stream_writev (mongoc_stream_t *stream,
                      mongoc_iovec_t *iov,
                      size_t iovcnt,
                      int32_t timeout_msec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_stream_t.</li> <li><b>iov</b>: A vector of mongoc_iovec_t.</li> <li><b>iovcnt</b>: The number of items in <b>iov</b>.</li> <li><b>timeout_msec</b>: The number of milliseconds to block before indicating failure, or 0 for non-blocking. Negative values indicate the default timeout.</li>
</ul><p>The <b>mongoc_stream_writev()</b> function shall perform a write to a mongoc_stream_t. It's modeled on the API and semantics of <b>writev()</b>, though the parameters map only loosely.</p>
<p><b>Warning:</b></p> <p>The &quot;default timeout&quot; indicated by a negative value is both unspecified and unrelated to the documented default values for <b>*TimeoutMS</b> URI options. To specify a default timeout value for a <b>*TimeoutMS</b> URI option, use the <b>MONGOC_DEFAULT_*</b> constants defined in <b>mongoc-client.h</b>.</p><h2>RETURNS</h2>
<p>The number of bytes written on success, or <b>-1</b> upon failure and <b>errno</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
