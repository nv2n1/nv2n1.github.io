---
title: "mongoc_structured_log_level_t(3)"
name: "mongoc_structured_log_level_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_level_t/"
description: "mongoc_structured_log_level_t enumerates the available log levels for use with structured logging."
---

<pre><code>typedef enum {
   MONGOC_STRUCTURED_LOG_LEVEL_EMERGENCY = 0,
   MONGOC_STRUCTURED_LOG_LEVEL_ALERT = 1,
   MONGOC_STRUCTURED_LOG_LEVEL_CRITICAL = 2,
   MONGOC_STRUCTURED_LOG_LEVEL_ERROR = 3,
   MONGOC_STRUCTURED_LOG_LEVEL_WARNING = 4,
   MONGOC_STRUCTURED_LOG_LEVEL_NOTICE = 5,
   MONGOC_STRUCTURED_LOG_LEVEL_INFO = 6,
   MONGOC_STRUCTURED_LOG_LEVEL_DEBUG = 7,
   MONGOC_STRUCTURED_LOG_LEVEL_TRACE = 8,
} mongoc_structured_log_level_t;</code></pre><p>mongoc_structured_log_level_t enumerates the available log levels for use with structured logging.</p><h2>FUNCTIONS</h2> <h3>mongoc_structured_log_get_level_name()</h3> <h3>Synopsis</h3> 
<pre>const char *
mongoc_structured_log_get_level_name (mongoc_structured_log_level_t level);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>level</b>: Log level as a mongoc_structured_log_level_t.</dd>
</dl><h3>Returns</h3>
<p>If the level is known, returns a pointer to a constant string that should not be freed. If the level has no known name, returns NULL.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_get_named_level()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_get_named_level (const char *name, mongoc_structured_log_level_t *out);
</pre>
<p>Look up a log level by name. Case insensitive.</p> <h3>Parameters</h3> <ul> <li><b>name</b>: A name to look up as a log level.</li> <li><b>out</b>: On success, the corresponding mongoc_structured_log_level_t is written here.</li>
</ul><h3>Returns</h3>
<p>If the level name is known, returns <b>true</b> and writes the level enum to <b>*out</b>. If the level name is not known, returns <b>false</b> and does not write <b>*out</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
