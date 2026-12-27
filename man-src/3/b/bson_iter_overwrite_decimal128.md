---
title: "bson_iter_overwrite_decimal128(3)"
name: "bson_iter_overwrite_decimal128"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_overwrite_decimal128/"
description: "bson_iter_overwrite_decimal128 – The bson_iter_overwrite_decimal128() function shall overwrite the contents of a BSON_TYPE_DECIMAL128 element in place."
---

<pre><code>bool
bson_iter_overwrite_decimal128 (bson_iter_t *iter, const bson_decimal128_t *value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>value</b>: The new Decimal128 value.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_iter_overwrite_decimal128() function shall overwrite the contents of a BSON_TYPE_DECIMAL128 element in place.</p>
<p>This may only be done when the underlying bson document allows mutation.</p>
<p>It is a programming error to call this function when <b>iter</b> is not observing an element of type BSON_TYPE_DECIMAL128.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
