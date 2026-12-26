---
title: "mongoc_write_concern_destroy(3)"
name: "mongoc_write_concern_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_destroy/"
description: "mongoc_write_concern_destroy – Frees all resources associated with the write concern structure."
---

<pre><code>void
mongoc_write_concern_destroy (mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees all resources associated with the write concern structure. Does nothing if <b>write_concern</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
