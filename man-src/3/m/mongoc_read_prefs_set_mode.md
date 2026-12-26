---
title: "mongoc_read_prefs_set_mode(3)"
name: "mongoc_read_prefs_set_mode"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_set_mode/"
description: "mongoc_read_prefs_set_mode – Sets the read preference mode."
---

<pre><code>void
mongoc_read_prefs_set_mode (mongoc_read_prefs_t *read_prefs,
                            mongoc_read_mode_t mode);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li> <li><b>mode</b>: A mongoc_read_mode_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the read preference mode. See the MongoDB website for more information on Read Preferences &lt;https://www.mongodb.com/docs/manual/core/read-preference/&gt;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
