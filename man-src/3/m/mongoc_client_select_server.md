---
title: "mongoc_client_select_server(3)"
name: "mongoc_client_select_server"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_select_server/"
description: "mongoc_client_select_server – Choose a server for an operation, according to the logic described in the Server Selection Spec."
---

<pre><code>mongoc_server_description_t *
mongoc_client_select_server (mongoc_client_t *client,
                             bool for_writes,
                             const mongoc_read_prefs_t *prefs,
                             bson_error_t *error);</code></pre><p>Choose a server for an operation, according to the logic described in the Server Selection Spec.</p><p>Use this function only for building a language driver that wraps the C Driver. When writing applications in C, higher-level functions automatically select a suitable server.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>for_writes</b>: Whether to choose a server suitable for writes or reads.</li> <li><b>prefs</b>: An optional mongoc_read_prefs_t. If <b>for_writes</b> is true, <b>prefs</b> must be NULL. Otherwise, use <b>prefs</b> to customize server selection, or pass NULL to use read preference PRIMARY.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>RETURNS</h2>
<p>A mongoc_server_description_t that must be freed with mongoc_server_description_destroy(). If no suitable server is found, returns NULL and <b>error</b> is filled out.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
