---
title: "mongoc_collection_update(3)"
name: "mongoc_collection_update"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_update/"
description: "mongoc_collection_update – To pass additional options, use mongoc_collection_update_one(), mongoc_collection_update_many(), or mongoc_collection_replace_one()."
---

<pre><code>bool
mongoc_collection_update (mongoc_collection_t *collection,
                          mongoc_update_flags_t flags,
                          const bson_t *selector,
                          const bson_t *update,
                          const mongoc_write_concern_t *write_concern,
                          bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>flags</b>: A bitwise or of mongoc_update_flags_t.</li> <li><b>selector</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to match documents for updating.</li> <li><b>update</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the update to perform. If updating with a pipeline, a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; array.</li> <li><b>write_concern</b>: A mongoc_write_concern_t.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p><b>Note:</b></p> <p>To pass additional options, use mongoc_collection_update_one(), mongoc_collection_update_many(), or mongoc_collection_replace_one().</p><p>This function shall update documents in <b>collection</b> that match <b>selector</b>.</p>
<p>By default, updates only a single document. Set flags to <b>MONGOC_UPDATE_MULTI_UPDATE</b> to update multiple documents.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>A write concern timeout or write concern error is considered a failure.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
