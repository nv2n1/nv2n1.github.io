---

title: "bson_iter_init(3)"
name: "bson_iter_init"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_iter_init/"
description: "bson_iter_init – The bson_iter_init() function shall initialize iter to iterate upon the BSON document bson."
---

<pre><code>bool
bson_iter_init (bson_iter_t *iter, const bson_t *bson);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>iter</b>: A bson_iter_t.</li> <li><b>bson</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>The <b>bson_iter_init()</b> function shall initialize <b>iter</b> to iterate upon the BSON document <b>bson</b>. Upon initialization, <b>iter</b> is placed before the first element. Callers must call bson_iter_next(), bson_iter_find(), or bson_iter_find_case() to advance to an element.</p> <h2>RETURNS</h2>
<p>Returns true if the iter was successfully initialized.</p> <h2>EXAMPLE</h2> 
<pre>static void
print_doc_id (const bson_t *doc)
{
   bson_iter_t iter;
   bson_oid_t oid;
   char oidstr[25];
   if (bson_iter_init (&amp;iter, doc) &amp;&amp; bson_iter_find (&amp;iter, &quot;_id&quot;) &amp;&amp;
       BSON_ITER_HOLDS_OID (&amp;iter)) {
      bson_iter_oid (&amp;iter, &amp;oid);
      bson_oid_to_string (&amp;oid, oidstr);
      printf (&quot;%s\n&quot;, oidstr);
   } else {
      printf (&quot;Document is missing _id.\n&quot;);
   }
}
/* alternatively */
static void
print_doc_id (const bson_t *doc)
{
   bson_iter_t iter;
   bson_oid_t oid;
   char oidstr[25];
   if (bson_iter_init_find (&amp;iter, doc, &quot;_id&quot;) &amp;&amp; BSON_ITER_HOLDS_OID (&amp;iter)) {
      bson_iter_oid (&amp;iter, &amp;oid);
      bson_oid_to_string (&amp;oid, oidstr);
      printf (&quot;%s\n&quot;, oidstr);
   } else {
      printf (&quot;Document is missing _id.\n&quot;);
   }
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
