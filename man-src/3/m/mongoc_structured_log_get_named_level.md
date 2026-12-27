---
title: "mongoc_structured_log_get_named_level(3)"
name: "mongoc_structured_log_get_named_level"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_get_named_level/"
description: "mongoc_structured_log_get_named_level – Look up a log level by name."
---

<pre><code>bool
mongoc_structured_log_get_named_level (const char *name, mongoc_structured_log_level_t *out);</code></pre><p>Look up a log level by name. Case insensitive.</p><h2>PARAMETERS</h2> <ul> <li><b>name</b>: A name to look up as a log level.</li> <li><b>out</b>: On success, the corresponding mongoc_structured_log_level_t is written here.</li>
</ul><h2>RETURNS</h2>
<p>If the level name is known, returns <b>true</b> and writes the level enum to <b>*out</b>. If the level name is not known, returns <b>false</b> and does not write <b>*out</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
