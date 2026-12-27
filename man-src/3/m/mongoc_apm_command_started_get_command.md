---
title: "mongoc_apm_command_started_get_command(3)"
name: "mongoc_apm_command_started_get_command"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_command_started_get_command/"
description: "mongoc_apm_command_started_get_command – Returns this event's command."
---

<pre><code>const bson_t *
mongoc_apm_command_started_get_command (
   const mongoc_apm_command_started_t *event);</code></pre><p>Returns this event's command. The data is only valid in the scope of the callback that receives this event; copy it if it will be accessed after the callback returns.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_command_started_t.</dd>
</dl><h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that should not be modified or freed.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
