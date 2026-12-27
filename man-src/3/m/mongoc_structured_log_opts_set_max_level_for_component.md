---
title: "mongoc_structured_log_opts_set_max_level_for_component(3)"
name: "mongoc_structured_log_opts_set_max_level_for_component"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_set_max_level_for_component/"
description: "mongoc_structured_log_opts_set_max_level_for_component – Sets the maximum log level per-component."
---

<pre><code>bool
mongoc_structured_log_opts_set_max_level_for_component (mongoc_structured_log_opts_t *opts,
                                                        mongoc_structured_log_component_t component,
                                                        mongoc_structured_log_level_t level);</code></pre><p>Sets the maximum log level per-component. Only log messages at or below this severity level will be passed to mongoc_structured_log_func_t.</p><p>By default, each component's log level may come from environment variables. See mongoc_structured_log_opts_set_max_levels_from_env().</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>component</b>: The component to set a max log level. for, as a mongoc_structured_log_component_t.</li> <li><b>level</b>: The new max log level for this component, as a mongoc_structured_log_level_t.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> on success, or <b>false</b> if the supplied parameters were incorrect.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
