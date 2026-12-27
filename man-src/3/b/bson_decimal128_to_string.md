---
title: "bson_decimal128_to_string(3)"
name: "bson_decimal128_to_string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_decimal128_to_string/"
description: "bson_decimal128_to_string – Converts dec into a printable string."
---

<pre><code>void
bson_decimal128_to_string (const bson_decimal128_t *dec, char *str);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>dec</b>: A bson_decimal128_t.</li> <li><b>str</b>: A location of length BSON_DECIMAL128_STRING for the resulting string.</li>
</ul><h2>DESCRIPTION</h2>
<p>Converts <b>dec</b> into a printable string.</p> <h2>EXAMPLE</h2> 
<pre>char decimal128_string[BSON_DECIMAL128_STRING];
bson_decimal128_to_string (&amp;decimal128t, decimal128_string);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
