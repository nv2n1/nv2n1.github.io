---
title: "mongoc_read_prefs_add_tag(3)"
name: "mongoc_read_prefs_add_tag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_prefs_add_tag/"
description: "mongoc_read_prefs_add_tag – This function shall add a tag to a read preference."
---

<pre><code>void
mongoc_read_prefs_add_tag (mongoc_read_prefs_t *read_prefs, const bson_t *tag);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>read_prefs</b>: A mongoc_read_prefs_t.</li> <li><b>tag</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function shall add a tag to a read preference.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
