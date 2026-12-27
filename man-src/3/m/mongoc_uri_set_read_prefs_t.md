---
title: "mongoc_uri_set_read_prefs_t(3)"
name: "mongoc_uri_set_read_prefs_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_read_prefs_t/"
description: "mongoc_uri_set_read_prefs_t – Sets a MongoDB URI's read preferences, after the URI has been parsed from a string."
---

<pre><code>void
mongoc_uri_set_read_prefs_t (mongoc_uri_t *uri,
                             const mongoc_read_prefs_t *prefs);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>rc</b>: A mongoc_read_prefs_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets a MongoDB URI's read preferences, after the URI has been parsed from a string.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
