---
title: "mongoc_client_get_server_descriptions(3)"
name: "mongoc_client_get_server_descriptions"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_server_descriptions/"
description: "mongoc_client_get_server_descriptions – Fetches an array of mongoc_server_description_t structs for all known servers in the topology."
---

<pre><code>mongoc_server_description_t **
mongoc_client_get_server_descriptions (const mongoc_client_t *client,
                                       size_t *n);</code></pre><p>Fetches an array of mongoc_server_description_t structs for all known servers in the topology. Returns no servers until the client connects. Returns a single server if the client is directly connected, or all members of a replica set if the client's MongoDB URI includes a "replicaSet" option, or all known mongos servers if the MongoDB URI includes a list of them.</p><pre><code>void
show_servers (const mongoc_client_t *client)
{
   bson_t *b = BCON_NEW ("ping", BCON_INT32 (1));
   bson_error_t error;
   bool r;
   mongoc_server_description_t **sds;
   size_t i, n;
   /* ensure client has connected */
   r = mongoc_client_command_simple (client, "db", b, NULL, NULL, &amp;error);
   if (!r) {
      MONGOC_ERROR ("could not connect: %s\n", error.message);
      return;
   }
   sds = mongoc_client_get_server_descriptions (client, &amp;n);
   for (i = 0; i &lt; n; ++i) {
      printf ("%s\n", mongoc_server_description_host (sds[i])-&gt;host_and_port);
   }
   mongoc_server_descriptions_destroy_all (sds, n);
   bson_destroy (&amp;b);
}</code></pre><h2>PARAMETERS</h2> <ul> <li><b>client</b>: A mongoc_client_t.</li> <li><b>n</b>: Receives the length of the descriptions array.</li>
</ul><h2>RETURNS</h2>
<p>A newly allocated array that must be freed with mongoc_server_descriptions_destroy_all().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
