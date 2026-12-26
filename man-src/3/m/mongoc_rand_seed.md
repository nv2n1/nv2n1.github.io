---
title: "mongoc_rand_seed(3)"
name: "mongoc_rand_seed"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_rand_seed/"
description: "mongoc_rand_seed – Seeds the mongoc random number generator with num bytes of entropy."
---

<pre><code>void
mongoc_rand_seed (const void *buf, int num);</code></pre><h2>DESCRIPTION</h2>
<p>Seeds the mongoc random number generator with num bytes of entropy.</p> <h2>PARAMETERS</h2> <ul> <li><b>buf</b>: A buffer.</li> <li><b>num</b>: An int of number of bytes in buf.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
