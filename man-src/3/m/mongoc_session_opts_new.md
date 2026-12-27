---
title: "mongoc_session_opts_new(3)"
name: "mongoc_session_opts_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_session_opts_new/"
description: "mongoc_session_opts_new – Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy()."
---

<pre><code>mongoc_session_opt_t *
mongoc_session_opts_new (void);</code></pre><p>Start a session with mongoc_client_start_session(), use the session for a sequence of operations and multi-document transactions, then free it with mongoc_client_session_destroy(). Any mongoc_cursor_t or mongoc_change_stream_t using a session must be destroyed before the session, and a session must be destroyed before the mongoc_client_t it came from.</p><p>By default, sessions are causally consistent &lt;https://www.mongodb.com/docs/manual/core/read-isolation-consistency-recency/#causal-consistency&gt;. To disable causal consistency, before starting a session create a mongoc_session_opt_t with mongoc_session_opts_new() and call mongoc_session_opts_set_causal_consistency(), then free the struct with mongoc_session_opts_destroy().</p><p>Unacknowledged writes are prohibited with sessions.</p><p>A mongoc_client_session_t must be used by only one thread at a time. Due to session pooling, mongoc_client_start_session() may return a session that has been idle for some time and is about to be closed after its idle timeout. Use the session within one minute of acquiring it to refresh the session and avoid a timeout.</p><p>See the example code for mongoc_session_opts_set_causal_consistency().</p><h2>RETURNS</h2>
<p>A new mongoc_session_opt_t that must be freed with mongoc_session_opts_destroy().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
