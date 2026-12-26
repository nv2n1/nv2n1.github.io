---
title: "mongoc_collection_remove(3)"
name: "mongoc_collection_remove"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_remove/"
description: "mongoc_collection_remove – To pass additional options, use mongoc_collection_delete_one() or mongoc_collection_delete_many()."
---

<pre><code>bool
mongoc_collection_remove (mongoc_collection_t *collection,
                          mongoc_remove_flags_t flags,
                          const bson_t *selector,
                          const mongoc_write_concern_t *write_concern,
                          bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>flags</b>: A mongoc_remove_flags_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to match documents.</li> <li><b>write_concern</b>: A mongoc_write_concern_t or <b>NULL</b>.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p><b>Note:</b></p> <p>To pass additional options, use mongoc_collection_delete_one() or mongoc_collection_delete_many().</p><p>This function shall remove documents in the given <b>collection</b> that match <b>selector</b>. The bson <b>selector</b> is not validated, simply passed along as appropriate to the server. As such, compatibility and errors should be validated in the appropriate server documentation.</p>
<p>If you want to limit deletes to a single document, provide <b>MONGOC_REMOVE_SINGLE_REMOVE</b> in <b>flags</b>.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
