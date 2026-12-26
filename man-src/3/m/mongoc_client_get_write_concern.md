---
title: "mongoc_client_get_write_concern(3)"
name: "mongoc_client_get_write_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_write_concern/"
description: "mongoc_client_get_write_concern – Retrieve the default write concern configured for the client instance."
---

<pre><code>const mongoc_write_concern_t *
mongoc_client_get_write_concern (const mongoc_client_t *client);</code></pre><p>Retrieve the default write concern configured for the client instance. The result should not be modified or freed.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client</b>: A mongoc_client_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_write_concern_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
