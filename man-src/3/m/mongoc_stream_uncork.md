---
title: "mongoc_stream_uncork(3)"
name: "mongoc_stream_uncork"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_uncork/"
description: "mongoc_stream_uncork – This function shall allow a previously corked socket to pass bytes to the underlying socket."
---

<pre><code>int
mongoc_stream_uncork (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><p>This function shall allow a previously corked socket to pass bytes to the underlying socket.</p>
<p><b>Note:</b></p> <p>Not all streams implement this function. Buffering generally works better.</p><h2>RETURNS</h2>
<p><b>0</b> on success, <b>-1</b> on failure and <b>errno</b> is set.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_buffered_new().</pre>

<pre>mongoc_stream_cork().</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
