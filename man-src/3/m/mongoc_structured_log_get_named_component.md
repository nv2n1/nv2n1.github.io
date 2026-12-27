---
title: "mongoc_structured_log_get_named_component(3)"
name: "mongoc_structured_log_get_named_component"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_get_named_component/"
description: "mongoc_structured_log_get_named_component – Look up a component by name."
---

<pre><code>bool
mongoc_structured_log_get_named_component (const char *name, mongoc_structured_log_component_t *out);</code></pre><p>Look up a component by name. Case insensitive.</p><h2>PARAMETERS</h2> <ul> <li><b>name</b>: A name to look up as a log component.</li> <li><b>out</b>: On success, the corresponding mongoc_structured_log_component_t is written here.</li>
</ul><h2>RETURNS</h2>
<p>If the component name is known, returns <b>true</b> and writes the component enum to <b>*out</b>. If the component name is not known, returns <b>false</b> and does not write <b>*out</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
