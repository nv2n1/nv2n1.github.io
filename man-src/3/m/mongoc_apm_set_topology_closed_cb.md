---
title: "mongoc_apm_set_topology_closed_cb(3)"
name: "mongoc_apm_set_topology_closed_cb"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_set_topology_closed_cb/"
description: "mongoc_apm_set_topology_closed_cb – Receive an event notification whenever the driver stops monitoring a server topology and destroys its mongoc_topology_description_t."
---

<pre><code>typedef void (*mongoc_apm_topology_closed_cb_t) (
   const mongoc_apm_topology_closed_t *event);
void
mongoc_apm_set_topology_closed_cb (mongoc_apm_callbacks_t *callbacks,
                                   mongoc_apm_topology_closed_cb_t cb);</code></pre><p>Receive an event notification whenever the driver stops monitoring a server topology and destroys its mongoc_topology_description_t.</p><h2>PARAMETERS</h2> <ul> <li><b>callbacks</b>: A mongoc_apm_callbacks_t.</li> <li><b>cb</b>: A function to call with a mongoc_apm_topology_closed_t whenever the driver stops monitoring a server topology and destroys its mongoc_topology_description_t.</li>
</ul><p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
