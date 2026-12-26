---
title: "mongoc_client_get_database_names(3)"
name: "mongoc_client_get_database_names"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_database_names/"
description: "mongoc_client_get_database_names – This function queries the MongoDB server for a list of known databases."
---

<p><b>Warning:</b></p> <p>Deprecated since version 1.9.0: Use mongoc_client_get_database_names_with_opts() instead.</p>
<h2>SYNOPSIS</h2>
<pre><code>char **
mongoc_client_get_database_names (mongoc_client_t *client, bson_error_t *error);</code></pre><h2>DESCRIPTION</h2>
<p>This function queries the MongoDB server for a list of known databases.</p>
<p>This function is considered a retryable read operation. Upon a transient error (a network error, errors due to replica set failover, etc.) the operation is safely retried once. If <b>retryreads</b> is false in the URI (see mongoc_uri_t) the retry behavior does not apply.</p> <h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>A <b>NULL</b> terminated vector of <b>NULL-byte</b> terminated strings. The result should be freed with <b>bson_strfreev()</b> &lt;https://www.mongoc.org/libbson/current/bson_strfreev.html&gt;.</p>
<p><b>NULL</b> is returned upon failure and <b>error</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
