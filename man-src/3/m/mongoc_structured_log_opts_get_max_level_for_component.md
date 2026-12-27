---
title: "mongoc_structured_log_opts_get_max_level_for_component(3)"
name: "mongoc_structured_log_opts_get_max_level_for_component"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_get_max_level_for_component/"
description: "mongoc_structured_log_opts_get_max_level_for_component – Returns the configured maximum log level for a specific component, as a mongoc_structured_log_level_t."
---

<pre><code>mongoc_structured_log_level_t
mongoc_structured_log_opts_get_max_level_for_component (const mongoc_structured_log_opts_t *opts,
                                                        mongoc_structured_log_component_t component);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>component</b>: Log component as a mongoc_structured_log_component_t.</li>
</ul><h2>RETURNS</h2>
<p>Returns the configured maximum log level for a specific component, as a mongoc_structured_log_level_t. This may be the last value set with mongoc_structured_log_opts_set_max_level_for_component() or mongoc_structured_log_opts_set_max_level_for_all_components(), or it may be the default obtained from environment variables. If an invalid or unknown component enum is given, returns the lowest log level.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
