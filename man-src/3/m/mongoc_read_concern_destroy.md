---
title: "mongoc_read_concern_destroy(3)"
name: "mongoc_read_concern_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_concern_destroy/"
description: "mongoc_read_concern_destroy – Frees all resources associated with the read concern structure."
---

<pre><code>void
mongoc_read_concern_destroy (mongoc_read_concern_t *read_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_concern</b>: A mongoc_read_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees all resources associated with the read concern structure. Does nothing if <b>read_concern</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
