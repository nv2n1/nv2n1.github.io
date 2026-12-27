---
title: "mongoc_read_prefs_set_max_staleness_seconds(3)"
name: "mongoc_read_prefs_set_max_staleness_seconds"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_set_max_staleness_seconds/"
description: "mongoc_read_prefs_set_max_staleness_seconds – Sets the maxStalenessSeconds to be used for the read preference."
---

<pre><code>void
mongoc_read_prefs_set_max_staleness_seconds (mongoc_read_prefs_t *read_prefs,
                                             int64_t max_staleness_seconds);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li> <li><b>max_staleness_seconds</b>: A positive integer or <b>MONGOC_NO_MAX_STALENESS</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the maxStalenessSeconds to be used for the read preference. Clients estimate the staleness of each secondary, and select for reads only those secondaries whose estimated staleness is less than or equal to maxStalenessSeconds.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
