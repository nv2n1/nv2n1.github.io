---
title: "mongoc_bulkwriteresult_insertresults(3)"
name: "mongoc_bulkwriteresult_insertresults"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteresult_insertresults/"
description: "mongoc_bulkwriteresult_insertresults – Returns the results of each individual insert operation that was successfully performed."
---

<pre><code>const bson_t *
mongoc_bulkwriteresult_insertresults (const mongoc_bulkwriteresult_t *self);</code></pre><h2>DESCRIPTION</h2>
<p>Returns the results of each individual insert operation that was successfully performed. Example:</p> 
<pre>{
  &quot;0&quot; : { &quot;insertedId&quot; : &quot;foo&quot; },
  &quot;1&quot; : { &quot;insertedId&quot; : &quot;bar&quot; }
}
</pre>
<p>Returns NULL if verbose results were not requested. Request verbose results with mongoc_bulkwriteopts_set_verboseresults().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
