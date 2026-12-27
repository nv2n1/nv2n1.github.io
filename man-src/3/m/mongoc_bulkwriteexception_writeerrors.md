---
title: "mongoc_bulkwriteexception_writeerrors(3)"
name: "mongoc_bulkwriteexception_writeerrors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteexception_writeerrors/"
description: "mongoc_bulkwriteexception_writeerrors – Returns a BSON document mapping model indexes to write errors."
---

<pre><code>const bson_t *
mongoc_bulkwriteexception_writeerrors (const mongoc_bulkwriteexception_t *self);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a BSON document mapping model indexes to write errors. Example:</p> 
<pre>{
  &quot;0&quot; : { &quot;code&quot; : 123, &quot;message&quot; : &quot;foo&quot;, &quot;details&quot; : {  } },
  &quot;1&quot; : { &quot;code&quot; : 456, &quot;message&quot; : &quot;bar&quot;, &quot;details&quot; : {  } }
}
</pre>
<p>Returns an empty document if there are no write errors.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
