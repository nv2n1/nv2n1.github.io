---
title: "mongoc_structured_log_opts_set_handler(3)"
name: "mongoc_structured_log_opts_set_handler"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_opts_set_handler/"
description: "mongoc_structured_log_opts_set_handler – Sets the function to be called to handle structured log messages, as a mongoc_structured_log_func_t."
---

<pre><code>void
mongoc_structured_log_opts_set_handler (mongoc_structured_log_opts_t *opts,
                                        mongoc_structured_log_func_t log_func,
                                        void *user_data);</code></pre><p>Sets the function to be called to handle structured log messages, as a mongoc_structured_log_func_t.</p><p>The callback is given a mongoc_structured_log_entry_t as a handle for obtaining additional information about the log message. This entry pointer is only valid during a callback, because it's a low cost reference to temporary data.</p><p>Structured log handlers must be thread-safe if they will be used with mongoc_client_pool_t. Handlers must avoid unbounded recursion, preferably by avoiding the use of any libmongoc client or pool which uses the same handler.</p><p>This function always replaces the default log handler from mongoc_structured_log_opts_new(), if it was still set. If the log_func is set to NULL, structured logging will be disabled.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: Structured log options, allocated with mongoc_structured_log_opts_new().</li> <li><b>log_func</b>: The handler to install, a mongoc_structured_log_func_t, or NULL to disable structured logging.</li> <li><b>user_data</b>: Optional user data, passed on to the handler.</li>
</ul><p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
