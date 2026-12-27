---
title: "mongoc_bulkwriteresult_updateresults(3)"
name: "mongoc_bulkwriteresult_updateresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteresult_updateresults/"
description: "mongoc_bulkwriteresult_updateresults – Returns the results of each individual update operation that was successfully performed."
---

<pre><code>const bson_t *
mongoc_bulkwriteresult_updateresults (const mongoc_bulkwriteresult_t *self);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the results of each individual update operation that was successfully performed. Example:</p> 
<pre>{
  &quot;0&quot; : { &quot;matchedCount&quot; : 2, &quot;modifiedCount&quot; : 2 },
  &quot;1&quot; : { &quot;matchedCount&quot; : 1, &quot;modifiedCount&quot; : 0, &quot;upsertedId&quot; : &quot;foo&quot; }
}
</pre>
<p>Returns NULL if verbose results were not requested. Request verbose results with mongoc_bulkwriteopts_set_verboseresults().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
