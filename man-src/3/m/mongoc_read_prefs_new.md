---
title: "mongoc_read_prefs_new(3)"
name: "mongoc_read_prefs_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_new/"
description: "mongoc_read_prefs_new – Creates a new mongoc_read_prefs_t using the mode specified."
---

<pre><code>mongoc_read_prefs_t *
mongoc_read_prefs_new (mongoc_read_mode_t read_mode);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_mode</b>: A mongoc_read_mode_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Creates a new mongoc_read_prefs_t using the mode specified.</p> <h2>RETURNS</h2>
<p>Returns a newly allocated mongoc_read_prefs_t that should be freed with mongoc_read_prefs_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
