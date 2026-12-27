---
title: "mongoc_stream_should_retry(3)"
name: "mongoc_stream_should_retry"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_should_retry/"
description: "mongoc_stream_should_retry – True if the stream is open and has encountered a retryable network error such as EAGAIN or if a TLS exchange is in progress and needs more data."
---

<pre><code>bool
mongoc_stream_should_retry (mongoc_stream_t *stream);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>stream</b>: A mongoc_stream_t.</dd>
</dl><h2>RETURNS</h2>
<p>True if the stream is open and has encountered a retryable network error such as EAGAIN or if a TLS exchange is in progress and needs more data.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
