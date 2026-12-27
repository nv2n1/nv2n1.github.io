---
title: "mongoc_structured_log_entry_get_message_string(3)"
name: "mongoc_structured_log_entry_get_message_string"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_entry_get_message_string/"
description: "mongoc_structured_log_entry_get_message_string – A string, guaranteed to be valid only during the lifetime of the structured log handler."
---

<pre><code>const char *
mongoc_structured_log_entry_get_message_string (const mongoc_structured_log_entry_t *entry);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h2>RETURNS</h2>
<p>A string, guaranteed to be valid only during the lifetime of the structured log handler. It should not be freed or modified.</p>
<p>Identical to the value of the <b>message</b> key in the document returned by mongoc_structured_log_entry_message_as_bson().</p>
<p>This is not a complete string representation of the structured log, but rather a standardized identifier for a particular log event.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
