---
title: "bson_decimal128_t(3)"
name: "bson_decimal128_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_decimal128_t/"
description: "BSON Decimal128 Abstraction"
---

<p>BSON Decimal128 Abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
#define BSON_DECIMAL128_STRING 43
#define BSON_DECIMAL128_INF "Infinity"
#define BSON_DECIMAL128_NAN "NaN"
typedef struct {
#if BSON_BYTE_ORDER == BSON_LITTLE_ENDIAN
   uint64_t low;
   uint64_t high;
#elif BSON_BYTE_ORDER == BSON_BIG_ENDIAN
   uint64_t high;
   uint64_t low;
#endif
} bson_decimal128_t;</code></pre><h2>DESCRIPTION</h2>
<p>The bson_decimal128_t structure represents the IEEE-754 Decimal128 data type. The type <b>bson_decimal128_t</b> is an aggregate that contains two <b>uint64_t</b>s, named <b>high</b> and <b>low</b>. The declaration and layout order between them depends on the endian order of the target platform: <b>low</b> will always correspond to the low-order bits of the Decimal128 object, while <b>high</b> corresponds to the high-order bits. The <b>bson_decimal128_t</b> always has a size of sixteen (<b>16</b>), and can be bit-cast to/from a <b>_Decimal128</b>.</p> <h2>EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
int
main (int argc, char *argv[])
{
   char string[BSON_DECIMAL128_STRING];
   bson_decimal128_t decimal128;
   bson_decimal128_from_string (&quot;100.00&quot;, &amp;decimal128);
   bson_decimal128_to_string (&amp;decimal128, string);
   printf (&quot;Decimal128 value: %s\n&quot;, string);
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
