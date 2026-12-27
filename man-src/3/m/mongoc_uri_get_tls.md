---
title: "mongoc_uri_get_tls(3)"
name: "mongoc_uri_get_tls"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_tls/"
description: "mongoc_uri_get_tls – Fetches a boolean indicating if TLS was specified for use in the URI."
---

<pre><code>bool
mongoc_uri_get_tls (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches a boolean indicating if TLS was specified for use in the URI.</p> <h2>RETURNS</h2>
<p>Returns a boolean, true indicating that TLS should be used. This returns true if <i>any</i> TLS option is specified.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
