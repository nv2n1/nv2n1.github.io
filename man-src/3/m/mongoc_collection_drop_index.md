---
title: "mongoc_collection_drop_index(3)"
name: "mongoc_collection_drop_index"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_drop_index/"
description: "mongoc_collection_drop_index – For more information, see mongoc_collection_drop_with_opts()."
---

<pre><code>bool
mongoc_collection_drop_index (mongoc_collection_t *collection,
                              const char *index_name,
                              bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>index_name</b>: A string containing the name of the index.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>For more information, see mongoc_collection_drop_with_opts(). This function is a thin wrapper, passing <b>NULL</b> in as <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; parameter.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
