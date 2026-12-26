---
title: "mongoc_uri_get_database(3)"
name: "mongoc_uri_get_database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_database/"
description: "mongoc_uri_get_database – Fetches the database portion of an URI if provided."
---

<pre><code>const char *
mongoc_uri_get_database (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the database portion of an URI if provided. This is the portion after the <b>/</b> but before the <b>?</b>.</p> <h2>RETURNS</h2>
<p>A string which should not be modified or freed or <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
