---
title: "mongoc_write_concern_get_wtimeout_int64(3)"
name: "mongoc_write_concern_get_wtimeout_int64"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_write_concern_get_wtimeout_int64/"
description: "mongoc_write_concern_get_wtimeout_int64 – Get the timeout in milliseconds that the server should wait before returning with a write concern timeout."
---

<pre><code>int64_t
mongoc_write_concern_get_wtimeout_int64 (const mongoc_write_concern_t *write_concern);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>write_concern</b>: A mongoc_write_concern_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Get the timeout in milliseconds that the server should wait before returning with a write concern timeout.</p>
<p>A value of 0 indicates no write timeout.</p> <h2>RETURNS</h2>
<p>Returns a 64-bit signed integer containing the timeout.</p>
<p><b>See also:</b></p> <pre>mongoc_write_concern_set_wtimeout_int64().</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
