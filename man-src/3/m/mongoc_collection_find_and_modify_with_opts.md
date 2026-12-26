---
title: "mongoc_collection_find_and_modify_with_opts(3)"
name: "mongoc_collection_find_and_modify_with_opts"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_collection_find_and_modify_with_opts/"
description: "mongoc_collection_find_and_modify_with_opts – Update and return an object."
---

<pre><code>bool
mongoc_collection_find_and_modify_with_opts (
   mongoc_collection_t *collection,
   const bson_t *query,
   const mongoc_find_and_modify_opts_t *opts,
   bson_t *reply,
   bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>collection</b>: A mongoc_collection_t.</li> <li><b>query</b>: A <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; containing the query to locate target document(s).</li> <li><b>opts</b>: A find and modify options. Must not be NULL.</li> <li><b>reply</b>: A maybe-<b>NULL</b> pointer to overwritable storage &lt;https://www.mongoc.org/libbson/current/lifetimes.html&gt; for a <b>bson_t</b> &lt;https://www.mongoc.org/libbson/current/bson_t.html&gt; to contain the results.</li> <li><b>error</b>: An optional location for a bson_error_t or <b>NULL</b>.</li>
</ul><h2>DESCRIPTION</h2>
<p>Update and return an object.</p>
<p><b>reply</b> is always initialized, and must be freed with <b>bson_destroy()</b> &lt;https://www.mongoc.org/libbson/current/bson_destroy.html&gt;.</p>
<p>If an unacknowledged write concern is set (through mongoc_find_and_modify_opts_append()), the output <b>reply</b> is always an empty document.</p>
<p>On success, the output <b>reply</b> contains the full server reply to the <b>findAndModify</b> command. See the MongoDB Manual page for findAndModify &lt;https://www.mongodb.com/docs/manual/reference/command/findAndModify/#output&gt; for the expected server reply.</p> <h2>ERRORS</h2>
<p>Errors are propagated via the <b>error</b> parameter.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if successful. Returns <b>false</b> and sets <b>error</b> if there are invalid arguments or a server or network error.</p>
<p>A write concern timeout or write concern error is considered a failure.</p> <h2>EXAMPLE</h2>
<p>See the example code for mongoc_find_and_modify_opts_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
