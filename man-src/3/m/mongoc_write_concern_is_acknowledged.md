---
title: "mongoc_write_concern_is_acknowledged(3)"
name: "mongoc_write_concern_is_acknowledged"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_is_acknowledged/"
description: "mongoc_write_concern_is_acknowledged – Test if this is an acknowledged or unacknowledged write concern."
---

<pre><code>bool
mongoc_write_concern_is_acknowledged (
   const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Test if this is an acknowledged or unacknowledged write concern.</p>
<p>If <b>write_concern</b> is NULL, returns true. (In other words, writes are acknowledged by default.)</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
