---
title: "mongoc_bulkwriteresult_deleteresults(3)"
name: "mongoc_bulkwriteresult_deleteresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteresult_deleteresults/"
description: "mongoc_bulkwriteresult_deleteresults – Returns the results of each individual delete operation that was successfully performed."
---

<pre><code>const bson_t *
mongoc_bulkwriteresult_deleteresults (const mongoc_bulkwriteresult_t *self);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the results of each individual delete operation that was successfully performed. Example:</p> 
<pre>{
  &quot;0&quot; : { &quot;deletedCount&quot; : 1 },
  &quot;1&quot; : { &quot;deletedCount&quot; : 2 }
}
</pre>
<p>Returns NULL if verbose results were not requested. Request verbose results with mongoc_bulkwriteopts_set_verboseresults().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
