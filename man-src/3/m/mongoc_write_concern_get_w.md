---
title: "mongoc_write_concern_get_w(3)"
name: "mongoc_write_concern_get_w"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_get_w/"
description: "mongoc_write_concern_get_w – Fetches the w parameter of the write concern."
---

<pre><code>int32_t
mongoc_write_concern_get_w (const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the <b>w</b> parameter of the write concern.</p> <h2>RETURNS</h2>
<p>Returns an integer containing the <b>w</b> value. If wmajority is set, this would be <b>MONGOC_WRITE_CONCERN_W_MAJORITY</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
