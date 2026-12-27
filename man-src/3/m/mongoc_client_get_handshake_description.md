---
title: "mongoc_client_get_handshake_description(3)"
name: "mongoc_client_get_handshake_description"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_handshake_description/"
description: "mongoc_client_get_handshake_description() is distinct from mongoc_client_get_server_description()."
---

<pre><code>mongoc_server_description_t *
mongoc_client_get_handshake_description (mongoc_client_t *client,
                                         uint32_t server_id,
                                         bson_t *opts,
                                         bson_error_t *error);</code></pre><p>Returns a description constructed from the initial handshake response to a server.</p><h2>DESCRIPTION</h2>
<p>mongoc_client_get_handshake_description() is distinct from mongoc_client_get_server_description(). mongoc_client_get_server_description() returns a server description constructed from monitoring, which may differ from the server description constructed from the connection handshake.</p>
<p>mongoc_client_get_handshake_description() will attempt to establish a connection to the server if a connection was not already established. It will perform the MongoDB handshake and authentication if required.</p>
<p>Use this function only for building a language driver that wraps the C Driver. When writing applications in C, higher-level functions automatically select a suitable server.</p> <h3>Single-threaded client behavior</h3>
<p>Single-threaded clients only have one active connection to each server. The one connection is used for both monitoring and application operations. However, the server description returned by mongoc_client_get_handshake_description() may still differ from the server description returned by mongoc_client_get_server_description(). Notably, if connected to a load balanced cluster, the server description returned by mongoc_client_get_server_description() will describe the load balancer server (mongoc_server_description_type() will return &quot;LoadBalancer&quot;). And the server description returned by mongoc_client_get_handshake_description() will describe the backing server.</p> <h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>server_id</b>: The ID of the server. This can be obtained from the server description of mongoc_client_select_server().</li> <li><b>opts</b>: Unused. Pass <b>NULL</b>.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>RETURNS</h2>
<p>A mongoc_server_description_t that must be freed with mongoc_server_description_destroy(). If a connection has not been successfully established to a server, returns <b>NULL</b> and <b>error</b> is filled out.</p> <h2>SEE ALSO</h2> <ul> <li>mongoc_client_select_server() To select a server from read preferences.</li> <li>mongoc_client_get_server_description() To obtain the server description from monitoring for a server.</li> <li>mongoc_server_description_type() To obtain the type of server from a server description.</li>
</ul><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
