---
title: "mongoc_uri_get_auth_mechanism(3)"
name: "mongoc_uri_get_auth_mechanism"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_auth_mechanism/"
description: "mongoc_uri_get_auth_mechanism – Fetches the authMechanism parameter to an URI if provided."
---

<pre><code>const char *
mongoc_uri_get_auth_mechanism (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the <b>authMechanism</b> parameter to an URI if provided.</p> <h2>RETURNS</h2>
<p>A string which should not be modified or freed. Returns <b>NULL</b> if the <b>authMechanism</b> parameter was not provided to <b>uri</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
