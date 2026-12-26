---
title: "mongoc_uri_get_replica_set(3)"
name: "mongoc_uri_get_replica_set"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_get_replica_set/"
description: "mongoc_uri_get_replica_set – Fetches the replicaSet parameter of an URI."
---

<pre><code>const char *
mongoc_uri_get_replica_set (const mongoc_uri_t *uri);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>uri</b>: A mongoc_uri_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the <b>replicaSet</b> parameter of an URI.</p> <h2>RETURNS</h2>
<p>Returns a string which should not be modified or freed. Returns <b>NULL</b> if the <b>replicaSet</b> parameter was not provided to <b>uri</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
