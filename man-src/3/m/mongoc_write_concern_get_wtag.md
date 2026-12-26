---
title: "mongoc_write_concern_get_wtag(3)"
name: "mongoc_write_concern_get_wtag"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_get_wtag/"
description: "mongoc_write_concern_get_wtag – A string containing the wtag setting if it has been set."
---

<pre><code>const char *
mongoc_write_concern_get_wtag (const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>A string containing the wtag setting if it has been set. Otherwise returns <b>NULL</b>.</p> <h2>RETURNS</h2>
<p>Returns a string which should not be modified or freed, or <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
