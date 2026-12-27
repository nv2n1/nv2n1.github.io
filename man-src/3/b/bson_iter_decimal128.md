---
title: "bson_iter_decimal128(3)"
name: "bson_iter_decimal128"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_decimal128/"
description: "bson_iter_decimal128 – Fetches the value from a BSON_TYPE_DECIMAL128 field."
---

<pre><code>#define BSON_ITER_HOLDS_DECIMAL128(iter) \
   (bson_iter_type ((iter)) == BSON_TYPE_DECIMAL128)
bool
bson_iter_decimal128 (const bson_iter_t *iter, /* IN */
                      bson_decimal128_t *dec); /* OUT */</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>dec</b>: A location for a bson_decimal128_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Fetches the value from a BSON_TYPE_DECIMAL128 field. You should verify that this is a BSON_TYPE_DECIMAL128 field before calling this function.</p> <h2>RETURNS</h2>
<p>true if type was BSON_TYPE_DECIMAL128, otherwise false.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
