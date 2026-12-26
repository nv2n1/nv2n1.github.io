---
title: "mongoc_stream_buffered_new(3)"
name: "mongoc_stream_buffered_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_buffered_new/"
description: "mongoc_stream_buffered_new – A newly allocated mongoc_stream_buffered_t on success, otherwise NULL."
---

<pre><code>mongoc_stream_t *
mongoc_stream_buffered_new (mongoc_stream_t *base_stream, size_t buffer_size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>base_stream</b>: A mongoc_stream_t to buffer.</li> <li><b>buffer_size</b>: A size_t containing the desired buffer size.</li>
</ul><p>This function shall create a new mongoc_stream_t that buffers bytes to and from the underlying <b>base_stream</b>.</p>
<p><b>buffer_size</b> will be used as the initial buffer size. It may grow past this size.</p>
<p><b>Warning:</b></p> <p>The internal buffer does not reduce in size once grown. Receiving a large message may result in a large allocation that persists until the returned mongoc_stream_t is freed with mongoc_stream_destroy().</p><h2>RETURNS</h2>
<p>A newly allocated mongoc_stream_buffered_t on success, otherwise <b>NULL</b>. This should be freed with mongoc_stream_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
