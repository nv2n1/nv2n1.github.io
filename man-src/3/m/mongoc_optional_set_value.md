---
title: "mongoc_optional_set_value(3)"
name: "mongoc_optional_set_value"
section: "3"
letter: "m"
url: "/docs/linux/man/3-mongoc_optional_set_value/"
description: "mongoc_optional_set_value – Sets a value on a mongoc_optional_t."
---

<pre><code>void
mongoc_optional_set_value (mongoc_optional_t *opt);</code></pre><p>Sets a value on a mongoc_optional_t. Once a value has been set, it cannot be unset, i.e. mongoc_optional_is_set will always return true after calling mongoc_optional_set_value.</p><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>opt</b>: A mongoc_optional_t.</dd>
</dl><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
