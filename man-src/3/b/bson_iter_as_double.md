---
title: "bson_iter_as_double(3)"
name: "bson_iter_as_double"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_as_double/"
description: "bson_iter_as_double – Fetches the current field as if it were a double."
---

<pre><code>double
bson_iter_as_double (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>Fetches the current field as if it were a double.</p>
<p><b>bson_iter_as_double()</b> will cast the following types to double</p> <ul> <li>BSON_TYPE_BOOL</li> <li>BSON_TYPE_DOUBLE</li> <li>BSON_TYPE_INT32</li> <li>BSON_TYPE_INT64</li>
</ul><p>Any other value will return 0.</p> <h2>RETURNS</h2>
<p>The value type casted to double.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
