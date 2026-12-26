---
title: "mongoc_read_concern_copy(3)"
name: "mongoc_read_concern_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_concern_copy/"
description: "mongoc_read_concern_copy – Performs a deep copy of read_concern."
---

<pre><code>mongoc_read_concern_t *
mongoc_read_concern_copy (const mongoc_read_concern_t *read_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_concern</b>: A mongoc_read_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Performs a deep copy of <b>read_concern</b>.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated copy of <b>read_concern</b> that should be freed with mongoc_read_concern_destroy() when no longer in use.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
