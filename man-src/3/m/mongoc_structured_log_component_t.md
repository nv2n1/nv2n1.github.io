---
title: "mongoc_structured_log_component_t(3)"
name: "mongoc_structured_log_component_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_component_t/"
description: "mongoc_structured_log_component_t enumerates the structured logging components."
---

<pre><code>typedef enum {
   MONGOC_STRUCTURED_LOG_COMPONENT_COMMAND = 0,
   MONGOC_STRUCTURED_LOG_COMPONENT_TOPOLOGY = 1,
   MONGOC_STRUCTURED_LOG_COMPONENT_SERVER_SELECTION = 2,
   MONGOC_STRUCTURED_LOG_COMPONENT_CONNECTION = 3,
} mongoc_structured_log_component_t;</code></pre><p>mongoc_structured_log_component_t enumerates the structured logging components. Applications should never rely on having an exhaustive list of all log components. Instead, use mongoc_structured_log_opts_set_max_level_for_all_components() to set a default level if needed.</p><h2>FUNCTIONS</h2> <h3>mongoc_structured_log_get_component_name()</h3> <h3>Synopsis</h3> 
<pre>const char *
mongoc_structured_log_get_component_name (mongoc_structured_log_component_t component);
</pre>
<h3>Parameters</h3> <dl> 
<dt>•</dt> 
<dd><b>component</b>: Log component as a mongoc_structured_log_component_t.</dd>
</dl><h3>Returns</h3>
<p>If the component is known, returns a pointer to a constant string that should not be freed. If the component has no known name, returns NULL.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h3>mongoc_structured_log_get_named_component()</h3> <h3>Synopsis</h3> 
<pre>bool
mongoc_structured_log_get_named_component (const char *name, mongoc_structured_log_component_t *out);
</pre>
<p>Look up a component by name. Case insensitive.</p> <h3>Parameters</h3> <ul> <li><b>name</b>: A name to look up as a log component.</li> <li><b>out</b>: On success, the corresponding mongoc_structured_log_component_t is written here.</li>
</ul><h3>Returns</h3>
<p>If the component name is known, returns <b>true</b> and writes the component enum to <b>*out</b>. If the component name is not known, returns <b>false</b> and does not write <b>*out</b>.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
