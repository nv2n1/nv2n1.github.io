---
title: "mongoc_structured_log_entry_t(3)"
name: "mongoc_structured_log_entry_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_entry_t/"
description: "mongoc_structured_log_entry_t is an opaque structure which represents the temporary state of an in-progress log entry."
---

<pre><code>typedef struct mongoc_structured_log_entry_t mongoc_structured_log_entry_t;</code></pre><p>mongoc_structured_log_entry_t is an opaque structure which represents the temporary state of an in-progress log entry. It can only be used during a mongoc_structured_log_func_t, it is not valid after the log handler returns. Use the functions below to query individual aspects of the log entry.</p><h2>FUNCTIONS</h2> <h3>mongoc_structured_log_entry_get_component()</h3> <h3>Synopsis</h3> 
<pre>mongoc_structured_log_component_t
mongoc_structured_log_entry_get_component (const mongoc_structured_log_entry_t *entry);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>The mongoc_structured_log_component_t associated with this log entry.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_entry_get_level()</h3> <h3>Synopsis</h3> 
<pre>mongoc_structured_log_level_t
mongoc_structured_log_entry_get_level (const mongoc_structured_log_entry_t *entry);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>The mongoc_structured_log_level_t associated with this log entry.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_entry_get_message_string()</h3> <h3>Synopsis</h3> 
<pre>const char *
mongoc_structured_log_entry_get_message_string (const mongoc_structured_log_entry_t *entry);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>A string, guaranteed to be valid only during the lifetime of the structured log handler. It should not be freed or modified.</p>
<p>Identical to the value of the <b>message</b> key in the document returned by mongoc_structured_log_entry_message_as_bson().</p>
<p>This is not a complete string representation of the structured log, but rather a standardized identifier for a particular log event.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_entry_message_as_bson()</h3> <h3>Synopsis</h3> 
<pre>bson_t *
mongoc_structured_log_entry_message_as_bson (const mongoc_structured_log_entry_t *entry);
</pre>
<p>Make a new copy, as a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;, of the log entry's standardized BSON representation. When possible, a log handler should avoid serializing log messages that will be discarded. Each call allocates an independent copy of the message that must be freed.</p> <h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>entry</b>: A mongoc_structured_log_entry_t pointer.</dd>
</dl><h3>Returns</h3>
<p>A new allocated <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; that must be freed with a call to <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
