---
title: "mongoc_stream_t(3)"
name: "mongoc_stream_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_stream_t/"
description: "mongoc_stream_t provides a generic streaming IO abstraction based on a struct of pointers interface."
---

<pre><code>typedef struct _mongoc_stream_t mongoc_stream_t</code></pre><p>mongoc_stream_t provides a generic streaming IO abstraction based on a struct of pointers interface. The idea is to allow wrappers, perhaps other language drivers, to easily shim their IO system on top of mongoc_stream_t.</p><p>The API for the stream abstraction is currently private and non-extensible.</p><h2>STREAM TYPES</h2>
<p>There are a number of built in stream types that come with mongoc. The default configuration is a buffered unix stream. If TLS is in use, that in turn is wrapped in a tls stream.</p>
<p><b>See also:</b></p> <pre>mongoc_stream_buffered_t</pre>

<pre>mongoc_stream_file_t</pre>

<pre>mongoc_stream_socket_t</pre>

<pre>mongoc_stream_tls_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
