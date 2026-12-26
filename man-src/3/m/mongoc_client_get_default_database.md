---
title: "mongoc_client_get_default_database(3)"
name: "mongoc_client_get_default_database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_client_get_default_database/"
description: "mongoc_client_get_default_database – Get the database named in the MongoDB connection URI, or NULL if the URI specifies none."
---

<pre><code>mongoc_database_t *
mongoc_client_get_default_database (mongoc_client_t *client);</code></pre><p>Get the database named in the MongoDB connection URI, or NULL if the URI specifies none.</p><p>Useful when you want to choose which database to use based only on the URI in a configuration file.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>client</b>: A mongoc_client_t.</dd>
</dl><h2>RETURNS</h2>
<p>A newly allocated mongoc_database_t that should be freed with mongoc_database_destroy().</p> <h2>EXAMPLE</h2>
<p>Default Database Example</p> 
<pre>/* default database is &quot;db_name&quot; */
mongoc_client_t *client = mongoc_client_new (&quot;mongodb://host/db_name&quot;);
mongoc_database_t *db = mongoc_client_get_default_database (client);
assert (!strcmp (&quot;db_name&quot;, mongoc_database_get_name (db)));
mongoc_database_destroy (db);
mongoc_client_destroy (client);
/* no default database */
client = mongoc_client_new (&quot;mongodb://host/&quot;);
db = mongoc_client_get_default_database (client);
assert (!db);
mongoc_client_destroy (client);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
