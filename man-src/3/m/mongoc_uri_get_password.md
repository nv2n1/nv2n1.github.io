---
title: "mongoc_uri_get_password(3)"
name: "mongoc_uri_get_password"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_password/"
description: "mongoc_uri_get_password – Fetches the password portion of an URI."
---

<pre><code>const char *
mongoc_uri_get_password (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the password portion of an URI.</p> <h2>RETURNS</h2>
<p>A string which should not be modified or freed if <b>uri</b> has a password specified, otherwise <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
