---
title: "mongoc_rand_add(3)"
name: "mongoc_rand_add"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_rand_add/"
description: "mongoc_rand_add – Mixes num bytes of data into the mongoc random number generator."
---

<pre><code>void
mongoc_rand_add (const void *buf, int num, double entropy);</code></pre><h2>DESCRIPTION</h2>
<p>Mixes num bytes of data into the mongoc random number generator. Entropy specifies a lower bound estimate of the randomness contained in buf.</p> <h2>PARAMETERS</h2> <ul> <li><b>buf</b>: A buffer.</li> <li><b>num</b>: An int of number of bytes in buf.</li> <li><b>entropy</b>: A double of randomness estimate in buf.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
