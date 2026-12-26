---
title: "mongoc_stream_setsockopt(3)"
name: "mongoc_stream_setsockopt"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_setsockopt/"
description: "mongoc_stream_setsockopt – 0 on success, otherwise -1 and errno is set."
---

<pre><code>int
mongoc_stream_setsockopt (mongoc_stream_t *stream,
                          int level,
                          int optname,
                          void *optval,
                          mongoc_socklen_t optlen);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>stream</b>: A mongoc_stream_t.</li> <li><b>level</b>: The level to pass to <b>setsockopt()</b>.</li> <li><b>optname</b>: The optname to pass to <b>setsockopt()</b>.</li> <li><b>optval</b>: The optval to pass to <b>setsockopt()</b>.</li> <li><b>optlen</b>: The optlen to pass to <b>setsockopt()</b>.</li>
</ul><p>This function is a wrapper around <b>setsockopt()</b> for streams that wrap sockets.</p> <h2>RETURNS</h2>
<p><b>0</b> on success, otherwise <b>-1</b> and <b>errno</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
