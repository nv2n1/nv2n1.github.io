---
title: "mongoc_client_start_session(3)"
name: "mongoc_client_start_session"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_start_session/"
description: "mongoc_client_start_session – Create a session for a sequence of operations."
---

<pre><code>mongoc_client_session_t *
mongoc_client_start_session (mongoc_client_t *client,
                             mongoc_session_opt_t *opts,
                             bson_error_t *error)</code></pre><p>Create a session for a sequence of operations.</p><p>Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy(). Any mongoc_cursor_t or mongoc_change_stream_t using a session must be destroyed before the session, and a session must be destroyed before the mongoc_client_t it came from.</p><p>By default, sessions are causally consistent &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. To disable causal consistency, before starting a session create a mongoc_session_opt_t with mongoc_session_opts_new() and call mongoc_session_opts_set_causal_consistency(), then free the struct with mongoc_session_opts_destroy().</p><p>Unacknowledged writes are prohibited with sessions.</p><p>A mongoc_client_session_t must be used by only one thread at a time. Due to session pooling, mongoc_client_start_session() may return a session that has been idle for some time and is about to be closed after its idle timeout. Use the session within one minute of acquiring it to refresh the session and avoid a timeout.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>opts</b>: An optional mongoc_session_opt_t.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>If successful, this function returns a newly allocated mongoc_client_session_t that should be freed with mongoc_client_session_destroy() when no longer in use. On error, returns NULL and sets <b>error</b>.</p> <h2>ERRORS</h2>
<p>This function can fail if the driver is not built with crypto support, if <b>opts</b> is misconfigured, or if the session is configured with options that the server does not support.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
