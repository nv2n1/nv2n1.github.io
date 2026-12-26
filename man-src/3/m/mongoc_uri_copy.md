---
title: "mongoc_uri_copy(3)"
name: "mongoc_uri_copy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_copy/"
description: "mongoc_uri_copy – Copies the entire contents of a URI."
---

<pre><code>mongoc_uri_t *
mongoc_uri_copy (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Copies the entire contents of a URI.</p> <h2>RETURNS</h2>
<p>A newly allocated mongoc_uri_t that should be freed with mongoc_uri_destroy(). May return <b>NULL</b> on invalid host.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
