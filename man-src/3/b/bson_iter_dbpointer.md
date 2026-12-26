---

title: "bson_iter_dbpointer(3)"
name: "bson_iter_dbpointer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_dbpointer/"
description: "bson_iter_dbpointer – Fetches the contents of a BSON_TYPE_DBPOINTER element."
---

<pre><code>void
bson_iter_dbpointer (const bson_iter_t *iter,
                     uint32_t *collection_len,
                     const char **collection,
                     const bson_oid_t **oid);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>collection_len</b>: A location for the length of the collection name.</li> <li><b>collection</b>: A location for the collection name..</li> <li><b>oid</b>: A location for a bson_oid_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Fetches the contents of a BSON_TYPE_DBPOINTER element.</p>
<p><b>Warning:</b></p> <p>The BSON_TYPE_DBPOINTER field type is deprecated by the BSON spec and should not be used in new code.</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
