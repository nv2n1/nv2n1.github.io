---
title: "mongoc_apm_topology_changed_get_previous_description(3)"
name: "mongoc_apm_topology_changed_get_previous_description"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_topology_changed_get_previous_description/"
description: "mongoc_apm_topology_changed_get_previous_description – Returns this event's previous description."
---

<pre><code>const mongoc_topology_description_t *
mongoc_apm_topology_changed_get_previous_description (
   const mongoc_apm_topology_changed_t *event);</code></pre><p>Returns this event's previous description. The data is only valid in the scope of the callback that receives this event; copy it if it will be accessed after the callback returns.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_topology_changed_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_topology_description_t that should not be modified or freed.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
