---
title: "mongoc_read_prefs_get_max_staleness_seconds(3)"
name: "mongoc_read_prefs_get_max_staleness_seconds"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_get_max_staleness_seconds/"
description: "mongoc_read_prefs_get_max_staleness_seconds – Clients estimate the staleness of each secondary, and select for reads only those secondaries whose estimated staleness is less than or equal to maxStalenessSeconds."
---

<pre><code>int64_t
mongoc_read_prefs_get_max_staleness_seconds (
   const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_prefs</b>: A mongoc_read_prefs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Clients estimate the staleness of each secondary, and select for reads only those secondaries whose estimated staleness is less than or equal to maxStalenessSeconds. The default is <b>MONGOC_NO_MAX_STALENESS</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
