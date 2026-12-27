---
title: "mongoc_client_session_with_transaction_cb_t(3)"
name: "mongoc_client_session_with_transaction_cb_t"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_session_with_transaction_cb_t/"
description: "mongoc_client_session_with_transaction_cb_t – Provide this callback to mongoc_client_session_with_transaction()."
---

<pre><code>typedef bool (*mongoc_client_session_with_transaction_cb_t) (
   mongoc_client_session_t *session,
   void *ctx,
   bson_t **reply,
   bson_error_t *error);</code></pre><p>Provide this callback to mongoc_client_session_with_transaction(). The callback should run a sequence of operations meant to be contained within a transaction. The callback should not attempt to start or commit transactions.</p><h2>PARAMETERS</h2> <ul> <li><b>session</b>: A mongoc_client_session_t.</li> <li><b>ctx</b>: A <b>void*</b> set to the the user-provided <b>ctx</b> passed to mongoc_client_session_with_transaction().</li> <li><b>reply</b>: An optional location for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; or <b>NULL</b>. The callback should set this if it runs any operations against the server and receives replies.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;. The callback should set this if it receives any errors while running operations against the server.</li>
</ul><h2>RETURN</h2>
<p>Returns <b>true</b> for success and <b>false</b> on failure. If <b>cb</b> returns <b>false</b> then it should also set <b>error</b>.</p>
<p><b>See also:</b></p> <pre>mongoc_client_session_with_transaction()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
