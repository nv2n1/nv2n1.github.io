---
title: "mongoc_structured_log_entry_message_as_bson(3)"
name: "mongoc_structured_log_entry_message_as_bson"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_entry_message_as_bson/"
description: "mongoc_structured_log_entry_message_as_bson – Make a new copy, as a bson_t <https://www.mongoc.org/libbson/current/bson_t.html>, of the log entry's standardized BSON representation."
---

<pre><code>bson_t *
mongoc_structured_log_entry_message_as_bson (const mongoc_structured_log_entry_t *entry);</code></pre><p>Make a new copy, as a bson_t &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;, of the log entry's standardized BSON representation. When possible, a log handler should avoid serializing log messages that will be discarded. Each call allocates an independent copy of the message that must be freed.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h2>RETURNS</h2>
<p>A new allocated <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that must be freed with a call to <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
