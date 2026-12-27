---
title: "mongoc_client_encryption_new(3)"
name: "mongoc_client_encryption_new"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_encryption_new/"
description: "mongoc_client_encryption_new – Create a new mongoc_client_encryption_t."
---

<pre><code>mongoc_client_encryption_t *
mongoc_client_encryption_new (mongoc_client_encryption_opts_t *opts,
                              bson_error_t *error);</code></pre><p>Create a new mongoc_client_encryption_t.</p><h2>PARAMETERS</h2> <ul> <li><b>opts</b>: A mongoc_client_encryption_opts_t.</li> <li><b>error</b>: A <b>bson_error_t</b> &lt;https://www.mongoc.org/libbson/current/bson_error_t.html&gt;.</li>
</ul><h2>RETURNS</h2>
<p>A new mongoc_client_encryption_t that must be freed with mongoc_client_encryption_destroy() if successful. Returns <b>NULL</b> and sets <b>error</b> otherwise.</p>
<p><b>See also:</b></p> <pre>mongoc_client_encryption_t</pre>

<pre>mongoc_client_encryption_opts_t</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
