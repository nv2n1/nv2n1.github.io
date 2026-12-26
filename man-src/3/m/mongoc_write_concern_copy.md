---
title: "mongoc_write_concern_copy(3)"
name: "mongoc_write_concern_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_copy/"
description: "mongoc_write_concern_copy – Performs a deep copy of write_concern."
---

<pre><code>mongoc_write_concern_t *
mongoc_write_concern_copy (const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Performs a deep copy of <b>write_concern</b>.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated copy of <b>write_concern</b> that should be freed with mongoc_write_concern_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
