---
title: "mongoc_structured_log_opts_set_max_level_for_all_components(3)"
name: "mongoc_structured_log_opts_set_max_level_for_all_components"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_set_max_level_for_all_components/"
description: "mongoc_structured_log_opts_set_max_level_for_all_components – Sets all per-component maximum log levels to the same value."
---

<pre><code>bool
mongoc_structured_log_opts_set_max_level_for_all_components (mongoc_structured_log_opts_t *opts,
                                                             mongoc_structured_log_level_t level);</code></pre><p>Sets all per-component maximum log levels to the same value. Only log messages at or below this severity level will be passed to mongoc_structured_log_func_t. Effective even for logging components not known at compile-time.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>level</b>: The max log level for all components, as a mongoc_structured_log_level_t.</li>
</ul><h2>RETURNS</h2>
<p>Returns <b>true</b> on success, or <b>false</b> if the supplied parameters were incorrect.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
