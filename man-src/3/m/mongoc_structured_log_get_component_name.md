---
title: "mongoc_structured_log_get_component_name(3)"
name: "mongoc_structured_log_get_component_name"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_get_component_name/"
description: "mongoc_structured_log_get_component_name – If the component is known, returns a pointer to a constant string that should not be freed."
---

<pre><code>const char *
mongoc_structured_log_get_component_name (mongoc_structured_log_component_t component);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>component</b>: Log component as a mongoc_structured_log_component_t.</dd>
</dl><h2>RETURNS</h2>
<p>If the component is known, returns a pointer to a constant string that should not be freed. If the component has no known name, returns NULL.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
