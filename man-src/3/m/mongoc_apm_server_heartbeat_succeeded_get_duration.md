---
title: "mongoc_apm_server_heartbeat_succeeded_get_duration(3)"
name: "mongoc_apm_server_heartbeat_succeeded_get_duration"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_server_heartbeat_succeeded_get_duration/"
description: "mongoc_apm_server_heartbeat_succeeded_get_duration – Returns this event's duration in microseconds."
---

<pre><code>int64_t
mongoc_apm_server_heartbeat_succeeded_get_duration (
   const mongoc_apm_server_heartbeat_succeeded_t *event);</code></pre><p>Returns this event's duration in microseconds.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_server_heartbeat_succeeded_t.</dd>
</dl><h2>RETURNS</h2>
<p>The event's duration.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
