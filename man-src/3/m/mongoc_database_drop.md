---
title: "mongoc_database_drop(3)"
name: "mongoc_database_drop"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_database_drop/"
description: "mongoc_database_drop – For more information, see mongoc_database_drop_with_opts()."
---

<pre><code>bool
mongoc_database_drop (mongoc_database_t *database, bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>database</b>: A mongoc_database_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>For more information, see mongoc_database_drop_with_opts(). This function is a thin wrapper, passing <b>NULL</b> in as <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; parameter.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
