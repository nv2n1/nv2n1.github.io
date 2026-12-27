---
title: "mongoc_error_has_label(3)"
name: "mongoc_error_has_label"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_error_has_label/"
description: "mongoc_error_has_label – Test whether a reply from a failed operation includes a specific error label."
---

<pre><code>bool
mongoc_error_has_label (const bson_t *reply, const char *label);</code></pre><p>Test whether a reply from a failed operation includes a specific error label. See Error Labels for details, and see mongoc_client_session_start_transaction() for example code that demonstrates their use.</p><h2>PARAMETERS</h2> <ul> <li><b>reply</b>: A non-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>label</b>: The label to test for, such as &quot;TransientTransactionError&quot; or &quot;UnknownTransactionCommitResult&quot;.</li>
</ul><h2>RETURNS</h2>
<p>Returns true if <b>reply</b> contains the error label.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
