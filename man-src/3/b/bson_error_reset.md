---
title: "bson_error_reset(3)"
name: "bson_error_reset"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_error_reset/"
description: "bson_error_reset – This function-like macro modifies a pointer to bson_error_t to be non-null, and clears any contained value using bson_error_clear()."
---

<pre><code>#define bson_error_reset(ErrorPointer)</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>ErrorPointer</b>: An l-value expression of type <b>bson_error_t*</b>. May be a null pointer.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This function-like macro modifies a pointer to bson_error_t to be non-null, and clears any contained value using bson_error_clear().</p>
<p>If the given pointer object is null, then the pointer is updated to point to a local anonymous bson_error_t object. After the evaluation of this macro, it is guaranteed that the given pointer is non-null.</p>
<p><b>Important:</b></p> <p>This function-like macro is not valid in C++!</p><h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
