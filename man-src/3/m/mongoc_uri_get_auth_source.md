---
title: "mongoc_uri_get_auth_source(3)"
name: "mongoc_uri_get_auth_source"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_auth_source/"
description: "mongoc_uri_get_auth_source – Fetches the authSource parameter of an URI if provided."
---

<pre><code>const char *
mongoc_uri_get_auth_source (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the <b>authSource</b> parameter of an URI if provided.</p> <h2>RETURNS</h2>
<p>A string which should not be modified or freed if the <b>authSource</b> parameter is provided, otherwise <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
