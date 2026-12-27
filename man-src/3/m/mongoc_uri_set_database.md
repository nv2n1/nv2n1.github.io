---
title: "mongoc_uri_set_database(3)"
name: "mongoc_uri_set_database"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_uri_set_database/"
description: "mongoc_uri_set_database – Sets the URI's database, after the URI has been parsed from a string."
---

<pre><code>bool
mongoc_uri_set_database (mongoc_uri_t *uri, const char *database);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>uri</b>: A mongoc_uri_t.</li> <li><b>database</b>: The new database name.</li>
</ul><h2>DESCRIPTION</h2>
<p>Sets the URI's database, after the URI has been parsed from a string.</p>
<p>The driver authenticates to this database if the connection string includes authentication credentials. This database is also the return value of mongoc_client_get_default_database().</p> <h2>RETURNS</h2>
<p>Returns false if the option cannot be set, for example if <b>database</b> is not valid UTF-8.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
