---
title: "mongoc_apm_topology_changed_get_topology_id(3)"
name: "mongoc_apm_topology_changed_get_topology_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_topology_changed_get_topology_id/"
description: "mongoc_apm_topology_changed_get_topology_id – Returns this event's topology id."
---

<pre><code>void
mongoc_apm_topology_changed_get_topology_id (
   const mongoc_apm_topology_changed_t *event, bson_oid_t *topology_id);</code></pre><p>Returns this event's topology id.</p><h2>PARAMETERS</h2> <ul> <li><b>event</b>: A mongoc_apm_topology_changed_t.</li> <li><b>topology_id</b>: A <b>bson_oid_t</b> &lt;https://www.mongoc.org/libbson/current/bson_oid_t.html&gt; to receive the event's topology_id.</li>
</ul><h2>RETURNS</h2>
<p>The event's topology id.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
