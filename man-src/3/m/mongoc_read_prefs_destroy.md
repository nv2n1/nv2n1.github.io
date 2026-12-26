---
title: "mongoc_read_prefs_destroy(3)"
name: "mongoc_read_prefs_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_destroy/"
description: "mongoc_read_prefs_destroy – Frees a read preference and all associated resources."
---

<pre><code>void
mongoc_read_prefs_destroy (mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_prefs</b>: A mongoc_read_prefs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees a read preference and all associated resources. Does nothing if <b>read_prefs</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
