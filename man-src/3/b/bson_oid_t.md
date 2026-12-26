---

title: "bson_oid_t(3)"
name: "bson_oid_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_oid_t/"
description: "BSON ObjectID Abstraction"
---

<p>BSON ObjectID Abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
typedef struct {
   uint8_t bytes[12];
} bson_oid_t;</code></pre><h2>DESCRIPTION</h2>
<p>The bson_oid_t structure contains the 12-byte ObjectId notation defined by the BSON ObjectID specification &lt;https://www.mongodb.com/docs/manual/reference/object-id/&gt;.</p>
<p>ObjectId is a 12-byte BSON type, constructed using:</p> <ul> <li>a 4-byte value representing the seconds since the Unix epoch (in Big Endian).</li> <li>a 5-byte random value.</li> <li>a 3-byte counter (Big Endian), starting with a random value.</li>
</ul><h2>STRING CONVERSION</h2>
<p>You can convert an Object ID to a string using bson_oid_to_string() and back with bson_oid_init_from_string().</p> <h2>HASHING</h2>
<p>A bson_oid_t can be used in hashtables using the function bson_oid_hash() and bson_oid_equal().</p> <h2>COMPARING</h2>
<p>A bson_oid_t can be compared to another using bson_oid_compare() for <b>qsort()</b> style comparing and bson_oid_equal() for direct equality.</p> <h2>VALIDATING</h2>
<p>You can validate that a string containing a hex-encoded ObjectID is valid using the function bson_oid_is_valid().</p> <h2>EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
#include &lt;stdio.h&gt;
int
main (int argc, char *argv[])
{
   bson_oid_t oid;
   char str[25];
   bson_oid_init (&amp;oid, NULL);
   bson_oid_to_string (&amp;oid, str);
   printf (&quot;%s\n&quot;, str);
   if (bson_oid_is_valid (str, sizeof str)) {
      bson_oid_init_from_string (&amp;oid, str);
   }
   printf (&quot;The UNIX time was: %u\n&quot;, (unsigned) bson_oid_get_time_t (&amp;oid));
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
