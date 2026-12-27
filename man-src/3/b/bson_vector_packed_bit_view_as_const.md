---
title: "bson_vector_packed_bit_view_as_const(3)"
name: "bson_vector_packed_bit_view_as_const"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_view_as_const/"
description: "Convert a bson_vector_packed_bit_view_t into a bson_vector_packed_bit_const_view_t."
---

<p>Convert a bson_vector_packed_bit_view_t into a bson_vector_packed_bit_const_view_t.</p> <h2>SYNOPSIS</h2>
<pre><code>bson_vector_packed_bit_const_view_t
bson_vector_packed_bit_view_as_const (bson_vector_packed_bit_view_t view);</code></pre><h2>PARAMETERS</h2> <dl> 
<dt>•</dt> 
<dd><b>view</b>: A valid bson_vector_packed_bit_view_t.</dd>
</dl><h2>DESCRIPTION</h2>
<p>This adds a <b>const</b> qualifier to the view without re-validating the underlying data.</p> <h2>RETURNS</h2>
<p>Always returns a bson_vector_packed_bit_const_view_t.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
