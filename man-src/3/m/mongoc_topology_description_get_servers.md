---
title: "mongoc_topology_description_get_servers(3)"
name: "mongoc_topology_description_get_servers"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_get_servers/"
description: "mongoc_topology_description_get_servers – Fetches an array of mongoc_server_description_t structs for all known servers in the topology."
---

<pre><code>mongoc_server_description_t **
mongoc_topology_description_get_servers (
   const mongoc_topology_description_t *td,
   size_t *n);</code></pre><p>Fetches an array of mongoc_server_description_t structs for all known servers in the topology.</p><h2>PARAMETERS</h2> <ul> <li><b>td</b>: A mongoc_topology_description_t.</li> <li><b>n</b>: Receives the length of the descriptions array.</li>
</ul><h2>RETURNS</h2>
<p>A newly allocated array that must be freed with mongoc_server_descriptions_destroy_all().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
