---
title: "mongoc_read_concern_get_level(3)"
name: "mongoc_read_concern_get_level"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_read_concern_get_level/"
description: "mongoc_read_concern_get_level – Returns the currently set read concern."
---

<pre><code>const char *
mongoc_read_concern_get_level (const mongoc_read_concern_t *read_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>read_concern</b>: A mongoc_read_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the currently set read concern.</p> <h2>RETURNS</h2>
<p>Returns the current readConcern. If none is set, returns NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
