---
title: "bson_copy_to_excluding_noinit(3)"
name: "bson_copy_to_excluding_noinit"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_copy_to_excluding_noinit/"
description: "bson_copy_to_excluding_noinit – The bson_copy_to_excluding_noinit() function shall copy all fields from src to dst except those specified by the variadic, NULL terminated list of keys starting from first_exclude."
---

<pre><code>void
bson_copy_to_excluding_noinit (const bson_t *src,
                               bson_t *dst,
                               const char *first_exclude,
                               ...);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>src</b>: A bson_t.</li> <li><b>dst</b>: A bson_t.</li> <li><b>first_exclude</b>: The first field name to exclude.</li>
</ul><h2>DESCRIPTION</h2>
<p>The bson_copy_to_excluding_noinit() function shall copy all fields from <b>src</b> to <b>dst</b> except those specified by the variadic, NULL terminated list of keys starting from <b>first_exclude</b>.</p>
<p>Does <b>not</b> call bson_init() on <b>dst</b>.</p>
<p><b>Warning:</b></p> <p>This is generally not needed except in very special situations.</p><h2>EXAMPLE</h2> 
<pre>#include &lt;bson/bson.h&gt;
int main ()
{
   bson_t bson;
   bson_t bson2;
   char *str;
   bson_init (&amp;bson);
   bson_append_int32 (&amp;bson, &quot;a&quot;, 1, 1);
   bson_append_int32 (&amp;bson, &quot;b&quot;, 1, 2);
   bson_append_int32 (&amp;bson, &quot;c&quot;, 1, 2);
   bson_init (&amp;bson2);
   bson_copy_to_excluding_noinit (&amp;bson, &amp;bson2, &quot;b&quot;, NULL);
   str = bson_as_relaxed_extended_json (&amp;bson2, NULL);
   /* Prints
    * { &quot;a&quot; : 1, &quot;c&quot; : 2 }
    */
   printf (&quot;%s\n&quot;, str);
   bson_free (str);
   bson_destroy (&amp;bson);
   bson_destroy (&amp;bson2);
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
