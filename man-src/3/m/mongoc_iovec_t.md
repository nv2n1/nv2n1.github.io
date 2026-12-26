---
title: "mongoc_iovec_t(3)"
name: "mongoc_iovec_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_iovec_t/"
description: "mongoc_iovec_t – The mongoc_iovec_t structure is a portability abstraction for consumers of the mongoc_stream_t interfaces."
---

<pre><code>#include &lt;mongoc/mongoc.h&gt;
#ifdef _WIN32
typedef struct {
   u_long iov_len;
   char *iov_base;
} mongoc_iovec_t;
#else
typedef struct iovec mongoc_iovec_t;
#endif</code></pre><p>The mongoc_iovec_t structure is a portability abstraction for consumers of the mongoc_stream_t interfaces. It allows for scatter/gather I/O through the socket subsystem.</p><p>Warning:</p><p>When writing portable code, beware of the ordering of iov_len and iov_base as they are different on various platforms. Therefore, you should not use C initializers for initialization.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
