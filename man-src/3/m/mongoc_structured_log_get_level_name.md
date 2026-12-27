---
title: "mongoc_structured_log_get_level_name(3)"
name: "mongoc_structured_log_get_level_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_get_level_name/"
description: "mongoc_structured_log_get_level_name – If the level is known, returns a pointer to a constant string that should not be freed."
---

<pre><code>const char *
mongoc_structured_log_get_level_name (mongoc_structured_log_level_t level);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>level</b>: Log level as a mongoc_structured_log_level_t.</dd>
</dl><h2>RETURNS</h2>
<p>If the level is known, returns a pointer to a constant string that should not be freed. If the level has no known name, returns NULL.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
