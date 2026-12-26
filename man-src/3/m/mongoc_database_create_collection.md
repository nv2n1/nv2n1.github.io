---
title: "mongoc_database_create_collection(3)"
name: "mongoc_database_create_collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_create_collection/"
description: "mongoc_database_create_collection – This function creates a mongoc_collection_t from the given mongoc_database_t."
---

<pre><code>mongoc_collection_t *
mongoc_database_create_collection (mongoc_database_t *database,
                                   const char *name,
                                   const bson_t *opts,
                                   bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>name</b>: The name of the new collection.</li> <li><b>opts</b>: An optional <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; for opts to the <b>create</b> command.</li> <li><b>error</b>: A location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>This function creates a mongoc_collection_t from the given mongoc_database_t.</p>
<p>If no write concern is provided in <b>opts</b>, the database's write concern is used.</p>
<p>The <b>encryptedFields</b> document in <b>opts</b> may be used to create a collection used for Queryable Encryption &lt;https://www.mongodb.com/docs/languages/c/c-driver/current/security/in-use-encryption/#std-label-c-queryable-encryption/&gt;.</p>
<p>For a list of all options, see the MongoDB Manual entry on the create command &lt;https://www.mongodb.com/docs/manual/reference/command/create/&gt;.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>This function returns a newly allocated mongoc_collection_t upon success, <b>NULL</b> upon failure and <b>error</b> is set.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
