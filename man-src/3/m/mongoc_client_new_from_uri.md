---
title: "mongoc_client_new_from_uri(3)"
name: "mongoc_client_new_from_uri"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_new_from_uri/"
description: "mongoc_client_new_from_uri – Creates a new mongoc_client_t using the mongoc_uri_t provided."
---

<pre><code>mongoc_client_t *
mongoc_client_new_from_uri (const mongoc_uri_t *uri);</code></pre><p>Creates a new mongoc_client_t using the mongoc_uri_t provided.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>RETURNS</h2>
<p>A newly allocated mongoc_client_t that should be freed with mongoc_client_destroy() when no longer in use. On error, <b>NULL</b> is returned and an error will be logged.</p>
<p><b>See also:</b></p> <pre>mongoc_client_new_from_uri_with_error()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
