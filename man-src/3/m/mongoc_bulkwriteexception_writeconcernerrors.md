---
title: "mongoc_bulkwriteexception_writeconcernerrors(3)"
name: "mongoc_bulkwriteexception_writeconcernerrors"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_bulkwriteexception_writeconcernerrors/"
description: "mongoc_bulkwriteexception_writeconcernerrors – Returns a BSON array of write concern errors."
---

<pre><code>const bson_t *
mongoc_bulkwriteexception_writeconcernerrors (const mongoc_bulkwriteexception_t *self);</code></pre><h2>DESCRIPTION</h2>
<p>Returns a BSON array of write concern errors. Example:</p> 
<pre>[
   { &quot;code&quot; : 123, &quot;message&quot; : &quot;foo&quot;, &quot;details&quot; : {  } },
   { &quot;code&quot; : 456, &quot;message&quot; : &quot;bar&quot;, &quot;details&quot; : {  } }
]
</pre>
<p>Returns an empty array if there are no write concern errors.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
