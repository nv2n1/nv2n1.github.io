---
title: "mongoc_topology_description_destroy(3)"
name: "mongoc_topology_description_destroy"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_destroy/"
description: "mongoc_topology_description_destroy – Frees all resources associated with the topology description."
---

<pre><code>void
mongoc_topology_description_destroy (mongoc_topology_description_t *description);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>description</b>: A mongoc_topology_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Frees all resources associated with the topology description. Does nothing if <b>description</b> is NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
