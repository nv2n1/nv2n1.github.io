---
title: "mongoc_client_session_commit_transaction(3)"
name: "mongoc_client_session_commit_transaction"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_commit_transaction/"
description: "mongoc_client_session_commit_transaction – Commit a multi-document transaction."
---

<pre><code>bool
mongoc_client_session_commit_transaction (mongoc_client_session_t *session,
                                          bson_t *reply,
                                          bson_error_t *error);</code></pre><p>Commit a multi-document transaction.</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>RETURN</h2>
<p>Returns true if the transaction was committed. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments, such as a session with no transaction in progress, or if there is a server or network error.</p>
<p>If a <b>reply</b> is supplied, it is always initialized and must be freed with <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
