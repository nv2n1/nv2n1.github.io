---
title: "mongoc_optional_copy(3)"
name: "mongoc_optional_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_optional_copy/"
description: "mongoc_optional_copy – Creates a deep copy of source into copy."
---

<pre><code>void
mongoc_optional_copy (const mongoc_optional_t *source, mongoc_optional_t *copy);</code></pre><p>Creates a deep copy of source into copy.</p><h2>PARAMETERS</h2> <ul> <li><b>source</b>: A mongoc_optional_t.</li> <li><b>copy</b>: An empty mongoc_optional_t. Values will be overwritten.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
