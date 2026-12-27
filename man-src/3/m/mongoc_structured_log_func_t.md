---
title: "mongoc_structured_log_func_t(3)"
name: "mongoc_structured_log_func_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_structured_log_func_t/"
description: "mongoc_structured_log_func_t – Callback function for mongoc_structured_log_opts_set_handler()."
---

<pre><code>typedef void (*mongoc_structured_log_func_t)
(const mongoc_structured_log_entry_t *entry, void *user_data);</code></pre><p>Callback function for mongoc_structured_log_opts_set_handler(). Structured log handlers must be thread-safe if they will be used with mongoc_client_pool_t. Handlers must avoid unbounded recursion, preferably by avoiding the use of any libmongoc client or pool which uses the same handler.</p><h2>PARAMETERS</h2> <ul> <li><b>entry</b>: A mongoc_structured_log_entry_t pointer, only valid during the handler invocation.</li> <li><b>user_data</b>: Optional user data from mongoc_structured_log_opts_set_handler().</li>
</ul><p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
