---
title: "bson_iter_binary_equal(3)"
name: "bson_iter_binary_equal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_binary_equal/"
description: "bson_iter_binary_equal – Compare two BSON_TYPE_BINARY fields for exact equality."
---

<pre><code>bool
bson_iter_binary_equal (const bson_iter_t *iter_a, const bson_iter_t *iter_b);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter_a</b>: A bson_iter_t.</li> <li><b>iter_b</b>: A bson_iter_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Compare two BSON_TYPE_BINARY fields for exact equality.</p>
<p>This is the preferred way to compare BSON Binary Vector subtype values for equality.</p> <h2>RETURNS</h2>
<p><b>true</b> if both iterators point to BSON_TYPE_BINARY fields with identical subtype and contents. <b>false</b> if there is any difference in subtype, length, or content, or if the fields are not binary type.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
