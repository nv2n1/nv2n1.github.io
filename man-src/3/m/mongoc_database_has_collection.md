---
title: "mongoc_database_has_collection(3)"
name: "mongoc_database_has_collection"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_has_collection/"
description: "mongoc_database_has_collection – This function checks to see if a collection exists on the MongoDB server within database."
---

<pre><code>bool
mongoc_database_has_collection (mongoc_database_t *database,
                                const char *name,
                                bson_error_t *error);</code></pre><p>This function checks to see if a collection exists on the MongoDB server within database.</p><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>name</b>: A string containing the name of the collection.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>If the function succeeds, it returns <b>true</b> if the collection exists and <b>false</b> if not, and in either case the fields of <b>error</b> are cleared, if <b>error</b> is not NULL.</p>
<p>Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
