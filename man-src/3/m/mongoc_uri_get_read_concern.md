---
title: "mongoc_uri_get_read_concern(3)"
name: "mongoc_uri_get_read_concern"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_read_concern/"
description: "mongoc_uri_get_read_concern – Fetches a read concern that is owned by the URI instance."
---

<pre><code>const mongoc_read_concern_t *
mongoc_uri_get_read_concern (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches a read concern that is owned by the URI instance. This read concern is configured based on URI parameters.</p> <h2>RETURNS</h2>
<p>Returns a mongoc_read_concern_t that should not be modified or freed if a read concern is provided to <b>uri</b>, otherwise <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
