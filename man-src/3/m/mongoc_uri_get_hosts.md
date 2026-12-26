---
title: "mongoc_uri_get_hosts(3)"
name: "mongoc_uri_get_hosts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_hosts/"
description: "mongoc_uri_get_hosts – Fetches a linked list of hosts that were defined in the URI (the comma-separated host section)."
---

<pre><code>const mongoc_host_list_t *
mongoc_uri_get_hosts (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches a linked list of hosts that were defined in the URI (the comma-separated host section).</p> <h2>RETURNS</h2>
<p>A linked list of mongoc_host_list_t structures that should not be modified or freed. Returns <b>NULL</b> if this URI's scheme is &quot;mongodb+srv://&quot;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
