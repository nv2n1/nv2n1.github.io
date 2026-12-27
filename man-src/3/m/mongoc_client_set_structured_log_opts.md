---
title: "mongoc_client_set_structured_log_opts(3)"
name: "mongoc_client_set_structured_log_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_set_structured_log_opts/"
description: "mongoc_client_set_structured_log_opts – Reconfigures this client's structured logging subsystem."
---

<pre><code>bool
mongoc_client_set_structured_log_opts (mongoc_client_t *client,
                                       const mongoc_structured_log_opts_t *opts);</code></pre><p>Reconfigures this client's structured logging subsystem. See Structured Logging.</p><p>This function must not be called on clients that are part of a mongoc_client_pool_t. Structured logging for pools must be configured with mongoc_client_pool_set_structured_log_opts() before the first call to mongoc_client_pool_pop().</p><p>The mongoc_structured_log_opts_t is copied by the client and may be safely destroyed by the caller after this API call completes. The application is responsible for ensuring any user_data referenced by opts remains valid for the lifetime of the client.</p><p>By default, the mongoc_client_t will have log options captured from the environment during mongoc_client_new(). See mongoc_structured_log_opts_new() for a list of the supported options.</p><p>The structured logging subsystem may be disabled by passing NULL as opts or equivalently by passing NULL as the mongoc_structured_log_func_t in mongoc_structured_log_opts_set_handler().</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>opts</b>: A mongoc_structured_log_opts_t allocated with mongoc_structured_log_opts_new(), or NULL to disable structured logging.</li>
</ul><h2>RETURNS</h2>
<p>Returns true when used correctly. If called on a pooled client, returns false and logs a warning.</p>
<p><b>See also:</b></p> <pre>Structured Logging</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
