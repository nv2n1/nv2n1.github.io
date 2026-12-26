---
title: "mongoc_collection_insert(3)"
name: "mongoc_collection_insert"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_insert/"
description: "mongoc_collection_insert – To pass additional options, use mongoc_collection_insert_one() or mongoc_collection_insert_many()."
---

<pre><code>bool
mongoc_collection_insert (mongoc_collection_t *collection,
                          mongoc_insert_flags_t flags,
                          const bson_t *document,
                          const mongoc_write_concern_t *write_concern,
                          bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>flags</b>: A mongoc_insert_flags_t.</li> <li><b>document</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt;.</li> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p><b>Note:</b></p> <p>To pass additional options, use mongoc_collection_insert_one() or mongoc_collection_insert_many().</p><p>This function shall insert <b>document</b> into <b>collection</b>.</p>
<p>If no <b>_id</b> element is found in <b>document</b>, then a <b>bson_oid_t</b> &lt;https://www.mongoc.org/libbson/current/bson_oid_t.html&gt; will be generated locally and added to the document. If you must know the inserted document's <b>_id</b>, generate it in your code and include it in the <b>document</b>. The <b>_id</b> you generate can be a <b>bson_oid_t</b> &lt;https://www.mongoc.org/libbson/current/bson_oid_t.html&gt; or any other non-array BSON type.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>A write concern timeout or write concern error is considered a failure.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
