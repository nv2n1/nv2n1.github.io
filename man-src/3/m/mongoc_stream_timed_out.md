---
title: "mongoc_stream_timed_out(3)"
name: "mongoc_stream_timed_out"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_timed_out/"
description: "mongoc_stream_timed_out – True if there has been a network timeout error on this stream."
---

<pre><code>bool
mongoc_stream_timed_out (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><p><b>Warning:</b></p> <p>Not all stream implementations consistently report timeouts. mongoc_stream_timed_out() may return false even if a timeout occurred.</p><h2>RETURNS</h2>
<p>True if there has been a network timeout error on this stream.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
