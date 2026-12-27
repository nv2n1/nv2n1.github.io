---
title: "bson_append_decimal128(3)"
name: "bson_append_decimal128"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_append_decimal128/"
description: "bson_append_decimal128 – The bson_append_decimal128() function shall append a new element to bson containing a Decimal 128."
---

<pre><code>#define BSON_APPEND_DECIMAL128(b, key, val) \
   bson_append_decimal128 (b, key, (int) strlen (key), val)
bool
bson_append_decimal128 (bson_t *bson,
                        const char *key,
                        int key_length,
                        const bson_decimal128_t *value);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: A bson_t.</li> <li><b>key</b>: An ASCII C string containing the name of the field.</li> <li><b>key_length</b>: The length of <b>key</b> in bytes, or -1 to determine the length with <b>strlen()</b>.</li> <li><b>value</b>: A bson_decimal128_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_append_decimal128() function shall append a new element to <b>bson</b> containing a Decimal 128.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if the operation was applied successfully. The function will fail if appending <b>value</b> grows <b>bson</b> larger than INT32_MAX.</p> <h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
