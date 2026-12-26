---

title: "bson_unichar_t(3)"
name: "bson_unichar_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_unichar_t/"
description: "Unicode Character Abstraction"
---

<p>Unicode Character Abstraction</p> <h2>SYNOPSIS</h2>
<pre><code>typedef uint32_t bson_unichar_t;</code></pre><h2>DESCRIPTION</h2>
<p>bson_unichar_t provides an abstraction on a single unicode character. It is the 32-bit representation of a character. As UTF-8 can contain multi-byte characters, this should be used when iterating through UTF-8 text.</p> <h2>EXAMPLE</h2> 
<pre>static void
print_each_char (const char *str)
{
   bson_unichar_t c;
   for (; *str; str = bson_utf8_next_char (str)) {
      c = bson_utf8_get_char (str);
      printf (&quot;The numberic value is %u.\n&quot;, (unsigned) c);
   }
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
