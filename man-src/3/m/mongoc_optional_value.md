---
title: "mongoc_optional_value(3)"
name: "mongoc_optional_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_optional_value/"
description: "mongoc_optional_value – Returns the value for a mongoc_optional_t."
---

<pre><code>bool
mongoc_optional_value (const mongoc_optional_t *opt);</code></pre><p>Returns the value for a mongoc_optional_t.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opt</b>: A mongoc_optional_t.</dd>
</dl><h2>RETURNS</h2>
<p>Returns the value that was set on the mongoc_optional_t. If no value was set, <b>false</b> is returned.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
