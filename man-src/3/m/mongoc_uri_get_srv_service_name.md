---
title: "mongoc_uri_get_srv_service_name(3)"
name: "mongoc_uri_get_srv_service_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_srv_service_name/"
description: "mongoc_uri_get_srv_service_name – Returns the SRV service name of a MongoDB URI."
---

<pre><code>const char *
mongoc_uri_get_srv_service_name (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Returns the SRV service name of a MongoDB URI.</p> <h2>RETURNS</h2>
<p>A string corresponding to the value of the srvServiceName URI option if present. Otherwise, the default value &quot;mongodb&quot;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
