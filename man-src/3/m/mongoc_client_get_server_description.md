---
title: "mongoc_client_get_server_description(3)"
name: "mongoc_client_get_server_description"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_server_description/"
description: "mongoc_client_get_server_description – Get information about the server specified by server_id."
---

<pre><code>mongoc_server_description_t *
mongoc_client_get_server_description (
   mongoc_client_t *client, uint32_t server_id);</code></pre><p>Get information about the server specified by server_id.</p><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>server_id</b>: An opaque id specifying the server.</li>
</ul><h2>RETURNS</h2>
<p>A mongoc_server_description_t that must be freed with mongoc_server_description_destroy(). If the server is no longer in the topology, returns NULL.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
