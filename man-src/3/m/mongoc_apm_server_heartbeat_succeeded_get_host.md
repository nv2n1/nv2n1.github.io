---
title: "mongoc_apm_server_heartbeat_succeeded_get_host(3)"
name: "mongoc_apm_server_heartbeat_succeeded_get_host"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_server_heartbeat_succeeded_get_host/"
description: "mongoc_apm_server_heartbeat_succeeded_get_host – Returns this event's host."
---

<pre><code>const mongoc_host_list_t *
mongoc_apm_server_heartbeat_succeeded_get_host (
   const mongoc_apm_server_heartbeat_succeeded_t *event);</code></pre><p>Returns this event's host. This mongoc_host_list_t is not part of a linked list, it is solely the server for this event. The data is only valid in the scope of the callback that receives this event; copy it if it will be accessed after the callback returns.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_server_heartbeat_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>A mongoc_host_list_t that should not be modified or freed.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
