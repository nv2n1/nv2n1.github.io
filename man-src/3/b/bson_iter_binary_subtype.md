---
title: "bson_iter_binary_subtype(3)"
name: "bson_iter_binary_subtype"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_binary_subtype/"
description: "bson_iter_binary_subtype – This function shall return the subtype of a BSON_TYPE_BINARY element."
---

<pre><code>bson_subtype_t
bson_iter_binary_subtype (const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>iter</b>: A bson_iter_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function shall return the subtype of a BSON_TYPE_BINARY element. It is a programming error to call this function on a field that is not of type BSON_TYPE_BINARY. You can check this with the BSON_ITER_HOLDS_BINARY() macro or bson_iter_type().</p>
<p>Equivalent to the <b>subtype</b> output parameter of bson_iter_binary().</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
