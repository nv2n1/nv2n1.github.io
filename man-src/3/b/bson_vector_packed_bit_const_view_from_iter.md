---
title: "bson_vector_packed_bit_const_view_from_iter(3)"
name: "bson_vector_packed_bit_const_view_from_iter"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_vector_packed_bit_const_view_from_iter/"
description: "Initialize a bson_vector_packed_bit_const_view_t from a bson_iter_t pointing to a valid Vector of packed_bit element type."
---

<p>Initialize a bson_vector_packed_bit_const_view_t from a bson_iter_t pointing to a valid Vector of <b>packed_bit</b> element type.</p> <h2>SYNOPSIS</h2>
<pre><code>bool
bson_vector_packed_bit_const_view_from_iter (bson_vector_packed_bit_const_view_t *view_out,
                                             const bson_iter_t *iter);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>view_out</b>: A bson_vector_packed_bit_const_view_t is written here on success.</li> <li><b>iter</b>: A valid bson_iter_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The provided iterator, which must point to some kind of BSON item, will be checked for a valid Vector of <b>packed_bit</b> element type. On success, a bson_vector_packed_bit_const_view_t is set to point to the same underlying bson_t buffer as the provided bson_iter_t. The view will only be valid until the containing document is destroyed or modified.</p> <h2>RETURNS</h2>
<p>Returns true if the view was successfully initialized.</p>
<p><b>See also:</b></p> <pre>bson_vector_packed_bit_view_from_iter()</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
