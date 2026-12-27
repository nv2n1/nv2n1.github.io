---
title: "bson_get_monotonic_time(3)"
name: "bson_get_monotonic_time"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_get_monotonic_time/"
description: "BSON Clock Abstraction"
---

<p>BSON Clock Abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>int64_t
bson_get_monotonic_time (void);
int
bson_gettimeofday (struct timeval *tv);</code></pre><h2>DESCRIPTION</h2>
<p>The clock abstraction in Libbson provides a cross-platform way to handle timeouts within the BSON library. It abstracts the differences in implementations of <b>gettimeofday()</b> as well as providing a monotonic (incrementing only) clock in microseconds.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
