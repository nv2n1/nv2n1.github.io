---
title: "mongoc_apm_command_succeeded_get_service_id(3)"
name: "mongoc_apm_command_succeeded_get_service_id"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_command_succeeded_get_service_id/"
description: "mongoc_apm_command_succeeded_get_service_id – Returns this event's service ID, which identifies the MongoDB service behind a load balancer, or NULL if not connected to a load balanced cluster."
---

<pre><code>const bson_oid_t *
mongoc_apm_command_succeeded_get_service_id (
   const mongoc_apm_command_succeeded_t *event);</code></pre><p>Returns this event's service ID, which identifies the MongoDB service behind a load balancer, or NULL if not connected to a load balanced cluster.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_command_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>A <b>bson_oid_t</b> &lt;https://www.mongoc.org/libbson/current/bson_oid_t.html&gt; that should not be modified or freed or <b>NULL</b>.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
