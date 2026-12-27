---
title: "bson_steal(3)"
name: "bson_steal"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_steal/"
description: "bson_steal – Efficiently transfer the contents of src to dst and destroy src."
---

<pre><code>bool
bson_steal (bson_t *dst, bson_t *src);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>dst</b>: An uninitialized bson_t.</li> <li><b>src</b>: A bson_t.</li>
</ul><h2>DESCRIPTION</h2>
<p>Efficiently transfer the contents of <b>src</b> to <b>dst</b> and destroy <b>src</b>.</p>
<p>Before calling this function, <b>src</b> must be initialized and <b>dst</b> must be uninitialized. After this function returns successfully, <b>src</b> is destroyed, and <b>dst</b> is initialized and must be freed with bson_destroy().</p>
<p>For example, if you have a higher-level structure that wraps a bson_t, use <b>bson_steal</b> to transfer BSON data into it:</p> 
<pre>typedef struct {
   bson_t bson;
} bson_wrapper_t;
bson_wrapper_t *
wrap_bson (bson_t *b)
{
   bson_wrapper_t *wrapper = bson_malloc (sizeof (bson_wrapper_t));
   if (bson_steal (&amp;wrapper-&gt;bson, b)) {
      return wrapper;
   }
   bson_free (wrapper);
   return NULL;
}
void
bson_wrapper_destroy (bson_wrapper_t *wrapper)
{
   bson_destroy (&amp;wrapper-&gt;bson);
   bson_free (wrapper);
}
int
main (int argc, char *argv[])
{
   bson_t bson = BSON_INITIALIZER;
   bson_wrapper_t *wrapper;
   BSON_APPEND_UTF8 (&amp;bson, &quot;key&quot;, &quot;value&quot;);
   /* now &quot;bson&quot; is destroyed */
   wrapper = wrap_bson (&amp;bson);
   /* clean up */
   bson_wrapper_destroy (wrapper);
}
</pre>
<h2>RETURNS</h2>
<p>Returns <b>true</b> if <b>src</b> was successfully moved to <b>dst</b>, <b>false</b> if <b>src</b> is invalid, or was statically initialized, or another error occurred.</p>
<p><b>See also:</b></p> <pre>bson_destroy_with_steal(), a lower-level function that returns the raw contents of a bson_t.</pre>

<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
