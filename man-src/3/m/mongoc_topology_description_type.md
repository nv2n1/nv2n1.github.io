---
title: "mongoc_topology_description_type(3)"
name: "mongoc_topology_description_type"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_topology_description_type/"
description: "mongoc_topology_description_type – This function returns a string, one of the topology types defined in the Server Discovery And Monitoring Spec:"
---

<pre><code>const char *
mongoc_topology_description_type (const mongoc_topology_description_t *td);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>td</b>: A mongoc_topology_description_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function returns a string, one of the topology types defined in the Server Discovery And Monitoring Spec:</p> <ul> <li>Unknown</li> <li>Single</li> <li>Sharded</li> <li>ReplicaSetNoPrimary</li> <li>ReplicaSetWithPrimary</li> <li>LoadBalanced</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
