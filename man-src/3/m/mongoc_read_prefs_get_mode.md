---
title: "mongoc_read_prefs_get_mode(3)"
name: "mongoc_read_prefs_get_mode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_get_mode/"
description: "mongoc_read_prefs_get_mode – Fetches the mongoc_read_mode_t for the read preference."
---

<pre><code>mongoc_read_mode_t
mongoc_read_prefs_get_mode (const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_prefs</b>: A mongoc_read_prefs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the mongoc_read_mode_t for the read preference.</p> <h2>RETURNS</h2>
<p>Returns the read preference mode.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
