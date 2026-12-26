---
title: "mongoc_read_prefs_is_valid(3)"
name: "mongoc_read_prefs_is_valid"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_is_valid/"
description: "mongoc_read_prefs_is_valid – Performs a consistency check of read_prefs to ensure it makes sense and can be satisfied."
---

<pre><code>bool
mongoc_read_prefs_is_valid (const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_prefs</b>: A mongoc_read_prefs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Performs a consistency check of <b>read_prefs</b> to ensure it makes sense and can be satisfied.</p>
<p>This only performs local consistency checks.</p> <h2>RETURNS</h2>
<p>Returns true if the read pref is valid.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
