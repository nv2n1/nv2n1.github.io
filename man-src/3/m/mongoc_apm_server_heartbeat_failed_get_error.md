---
title: "mongoc_apm_server_heartbeat_failed_get_error(3)"
name: "mongoc_apm_server_heartbeat_failed_get_error"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_server_heartbeat_failed_get_error/"
description: "mongoc_apm_server_heartbeat_failed_get_error – Copies this event's error info."
---

<pre><code>void
mongoc_apm_server_heartbeat_failed_get_error (
   const mongoc_apm_server_heartbeat_failed_t *event, bson_error_t *error);</code></pre><p>Copies this event's error info.</p><h2>PARAMETERS</h2> <ul> <li><b>event</b>: A mongoc_apm_server_heartbeat_failed_t.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt; to receive the event's error info.</li>
</ul><p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
