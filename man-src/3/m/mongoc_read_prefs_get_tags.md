---
title: "mongoc_read_prefs_get_tags(3)"
name: "mongoc_read_prefs_get_tags"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_get_tags/"
description: "mongoc_read_prefs_get_tags – Fetches any read preference tags that have been registered."
---

<pre><code>const bson_t *
mongoc_read_prefs_get_tags (const mongoc_read_prefs_t *read_prefs);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_prefs</b>: A mongoc_read_prefs_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches any read preference tags that have been registered.</p> <h2>RETURNS</h2>
<p>Returns a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
