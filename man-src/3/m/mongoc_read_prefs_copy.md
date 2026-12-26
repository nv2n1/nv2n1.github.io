---
title: "mongoc_read_prefs_copy(3)"
name: "mongoc_read_prefs_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_copy/"
description: "mongoc_read_prefs_copy – This function shall deep copy a read preference."
---

<pre><code>mongoc_read_prefs_t *
mongoc_read_prefs_copy (const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_prefs</b>: A mongoc_read_prefs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall deep copy a read preference.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated read preference that should be freed with mongoc_read_prefs_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
