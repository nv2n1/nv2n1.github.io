---
title: "mongoc_topology_description_has_writable_server(3)"
name: "mongoc_topology_description_has_writable_server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_has_writable_server/"
description: "mongoc_topology_description_has_writable_server – Determines if the topology has a writable server available, such as a primary, mongos, or standalone."
---

<pre><code>bool
mongoc_topology_description_has_writable_server (
   const mongoc_topology_description_t *td);</code></pre><p>Determines if the topology has a writable server available, such as a primary, mongos, or standalone. This function uses the driver's current knowledge of the state of the MongoDB server or servers it is connected to; it does no I/O and it does not block.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>td</b>: A mongoc_topology_description_t.</dd>
</dl><h2>RETURNS</h2>
<p>True if there is a known writable server.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
