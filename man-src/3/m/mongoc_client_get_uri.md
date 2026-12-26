---
title: "mongoc_client_get_uri(3)"
name: "mongoc_client_get_uri"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_uri/"
description: "mongoc_client_get_uri – Fetches the mongoc_uri_t used to create the client."
---

<pre><code>const mongoc_uri_t *
mongoc_client_get_uri (const mongoc_client_t *client);</code></pre><p>Fetches the mongoc_uri_t used to create the client.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client</b>: A mongoc_client_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_uri_t that should not be modified or freed.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
