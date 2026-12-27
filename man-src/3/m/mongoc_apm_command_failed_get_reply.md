---
title: "mongoc_apm_command_failed_get_reply(3)"
name: "mongoc_apm_command_failed_get_reply"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_apm_command_failed_get_reply/"
description: "mongoc_apm_command_failed_get_reply – Returns the server's reply to a command that failed."
---

<pre><code>const bson_t *
mongoc_apm_command_failed_get_reply (
   const mongoc_apm_command_failed_t *event);</code></pre><p>Returns the server's reply to a command that failed. The reply contains details about why the command failed. If no server reply was received, such as in the event of a network error, then the reply is a valid empty BSON document. The data is only valid in the scope of the callback that receives this event; copy it if it will be accessed after the callback returns.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>event</b>: A mongoc_apm_command_failed_t.</dd>
</dl><h2>RETURNS</h2>
<p>A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that should not be modified or freed.</p>
<p><b>See also:</b></p> <pre>Introduction to Application Performance Monitoring</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
