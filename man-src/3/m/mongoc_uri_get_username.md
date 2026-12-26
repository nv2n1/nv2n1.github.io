---
title: "mongoc_uri_get_username(3)"
name: "mongoc_uri_get_username"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_username/"
description: "mongoc_uri_get_username – Fetches the username portion of a URI."
---

<pre><code>const char *
mongoc_uri_get_username (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the username portion of a URI.</p> <h2>RETURNS</h2>
<p>Returns a string which should not be modified or freed if <b>uri</b> has a username provided, otherwise <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
