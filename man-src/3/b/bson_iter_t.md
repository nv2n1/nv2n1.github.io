---

title: "bson_iter_t(3)"
name: "bson_iter_t"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_t/"
description: "BSON Document Iterator"
---

<p>BSON Document Iterator</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;bson/bson.h&gt;
#define BSON_ITER_HOLDS_DOUBLE(iter) /* ... */
#define BSON_ITER_HOLDS_UTF8(iter) /* ... */
#define BSON_ITER_HOLDS_DOCUMENT(iter) /* ... */
#define BSON_ITER_HOLDS_ARRAY(iter) /* ... */
#define BSON_ITER_HOLDS_BINARY(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_INT8(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_FLOAT32(iter) /* ... */
#define BSON_ITER_HOLDS_VECTOR_PACKED_BIT(iter) /* ... */
#define BSON_ITER_HOLDS_UNDEFINED(iter) /* ... */
#define BSON_ITER_HOLDS_OID(iter) /* ... */
#define BSON_ITER_HOLDS_BOOL(iter) /* ... */
#define BSON_ITER_HOLDS_DATE_TIME(iter) /* ... */
#define BSON_ITER_HOLDS_NULL(iter) /* ... */
#define BSON_ITER_HOLDS_REGEX(iter) /* ... */
#define BSON_ITER_HOLDS_DBPOINTER(iter) /* ... */
#define BSON_ITER_HOLDS_CODE(iter) /* ... */
#define BSON_ITER_HOLDS_SYMBOL(iter) /* ... */
#define BSON_ITER_HOLDS_CODEWSCOPE(iter) /* ... */
#define BSON_ITER_HOLDS_INT32(iter) /* ... */
#define BSON_ITER_HOLDS_TIMESTAMP(iter) /* ... */
#define BSON_ITER_HOLDS_INT64(iter) /* ... */
#define BSON_ITER_HOLDS_DECIMAL128(iter) /* ... */
#define BSON_ITER_HOLDS_MAXKEY(iter) /* ... */
#define BSON_ITER_HOLDS_MINKEY(iter) /* ... */
#define BSON_ITER_HOLDS_INT(iter) \
   (BSON_ITER_HOLDS_INT32 (iter) || BSON_ITER_HOLDS_INT64 (iter))
#define BSON_ITER_HOLDS_NUMBER(iter) \
   (BSON_ITER_HOLDS_INT (iter) || BSON_ITER_HOLDS_DOUBLE (iter))
#define BSON_ITER_IS_KEY(iter, key) \
   (0 == strcmp ((key), bson_iter_key ((iter))))
typedef struct {
   /*&lt; private &gt;*/
} bson_iter_t;</code></pre><h2>DESCRIPTION</h2>
<p>bson_iter_t is a structure used to iterate through the elements of a bson_t. It is meant to be used on the stack and can be discarded at any time as it contains no external allocation. The contents of the structure should be considered private and may change between releases, however the structure size will not change.</p>
<p>The bson_t <i>MUST</i> be valid for the lifetime of the iter and it is an error to modify the bson_t while using the iter.</p> <h2>EXAMPLES</h2> 
<pre>bson_iter_t iter;
if (bson_iter_init (&amp;iter, my_bson_doc)) {
   while (bson_iter_next (&amp;iter)) {
      printf (&quot;Found a field named: %s\n&quot;, bson_iter_key (&amp;iter));
   }
}
</pre>

<pre>bson_iter_t iter;
if (bson_iter_init (&amp;iter, my_bson_doc) &amp;&amp; bson_iter_find (&amp;iter, &quot;my_field&quot;)) {
   printf (&quot;Found the field named: %s\n&quot;, bson_iter_key (&amp;iter));
}
</pre>

<pre>bson_iter_t iter;
bson_iter_t sub_iter;
if (bson_iter_init_find (&amp;iter, my_bson_doc, &quot;mysubdoc&quot;) &amp;&amp;
    (BSON_ITER_HOLDS_DOCUMENT (&amp;iter) || BSON_ITER_HOLDS_ARRAY (&amp;iter)) &amp;&amp;
    bson_iter_recurse (&amp;iter, &amp;sub_iter)) {
   while (bson_iter_next (&amp;sub_iter)) {
      printf (&quot;Found key \&quot;%s\&quot; in sub document.\n&quot;, bson_iter_key (&amp;sub_iter));
   }
}
</pre>

<pre>bson_iter_t iter;
if (bson_iter_init (&amp;iter, my_doc) &amp;&amp;
    bson_iter_find_descendant (&amp;iter, &quot;a.b.c.d&quot;, &amp;sub_iter)) {
   printf (&quot;The type of a.b.c.d is: %d\n&quot;, (int) bson_iter_type (&amp;sub_iter));
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
