---
title: "mongoc_topology_description_has_readable_server(3)"
name: "mongoc_topology_description_has_readable_server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_has_readable_server/"
description: "mongoc_topology_description_has_readable_server – Determines if the topology has a readable server available."
---

<pre><code>bool
mongoc_topology_description_has_readable_server (
  const mongoc_topology_description_t *td, const mongoc_read_prefs_t *prefs);</code></pre><p>Determines if the topology has a readable server available. Servers are filtered by the given read preferences only if the driver is connected to a replica set, otherwise the read preferences are ignored. This function uses the driver's current knowledge of the state of the MongoDB server or servers it is connected to; it does no I/O and it does not block.</p><h2>PARAMETERS</h2> <ul> <li><b>td</b>: A mongoc_topology_description_t.</li> <li><b>read_prefs</b>: A mongoc_read_prefs_t or <b>NULL</b> for default read preferences.</li>
</ul><h2>RETURNS</h2>
<p>True if there is a known server matching <b>prefs</b>.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
