---
title: "bson_error_clear(3)"
name: "bson_error_clear"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_error_clear/"
description: "bson_error_clear – If given a non-null pointer to a bson_error_t, this function will clear any error value that is stored in the pointed-to object."
---

<pre><code>void
bson_error_clear (bson_error_t *error);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>error</b>: A pointer to storage for a bson_error_t, or NULL.</dd>
</dl><h2>DESCRIPTION</h2>
<p>If given a non-null pointer to a bson_error_t, this function will clear any error value that is stored in the pointed-to object. If given a null pointer, this function has no effect.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
