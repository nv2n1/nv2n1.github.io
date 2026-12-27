---
title: "bson_decimal128_from_string(3)"
name: "bson_decimal128_from_string"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_decimal128_from_string/"
description: "bson_decimal128_from_string – Parses the string containing ascii encoded Decimal128 and initialize the bytes in dec."
---

<pre><code>bool
bson_decimal128_from_string (const char *string, bson_decimal128_t *dec);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>string</b>: A string containing ASCII encoded Decimal128.</li> <li><b>dec</b>: A bson_decimal128_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Parses the string containing ascii encoded Decimal128 and initialize the bytes in <b>dec</b>. See the Decimal128 specification &lt;https://github.com/mongodb/specifications/blob/master/source/bson-decimal128/decimal128.md&gt; for the exact string format.</p> <h2>RETURNS</h2>
<p>Returns <b>true</b> if valid Decimal128 string was provided, otherwise <b>false</b> and <b>dec</b> will be set to <b>NaN</b>.</p> <h2>EXAMPLE</h2> 
<pre>bson_decimal128_t dec;
bson_decimal128_from_string (&quot;1.00&quot;, &amp;dec);
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
