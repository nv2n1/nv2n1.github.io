---
title: "bson_reserve_buffer(3)"
name: "bson_reserve_buffer"
section: "3"
letter: "b"
url: "/docs/linux/man/3-bson_reserve_buffer/"
description: "bson_reserve_buffer – Grow the internal buffer of bson to total_size and set the document length to total_size."
---

<pre><code>uint8_t *
bson_reserve_buffer (bson_t *bson, uint32_t total_size);</code></pre><h2>PARAMETERS</h2> <ul> <li><b>bson</b>: An initialized bson_t.</li> <li><b>total_size</b>: The length in bytes of the new buffer.</li>
</ul><h2>DESCRIPTION</h2>
<p>Grow the internal buffer of <b>bson</b> to <b>total_size</b> and set the document length to <b>total_size</b>. Useful for eliminating copies when reading BSON bytes from a stream.</p>
<p>First, initialize <b>bson</b> with bson_init() or bson_new(), then call this function. After it returns, the length of <b>bson</b> is set to <b>total_size</b> but its contents are uninitialized memory: you must fill the contents with a BSON document of the correct length before any other operations.</p>
<p>The document must be freed with bson_destroy().</p>
<p>Note that, in this usage, the BSON header and footer bytes will not be verified or used by Libbson. The <b>bson_t</b> document length and buffer size limit are both set to <b>total_size</b> regardless of the value encoded in the document header.</p> <h2>RETURNS</h2>
<p>A pointer to the internal buffer, which is at least <b>total_size</b> bytes, or NULL if the space could not be allocated.</p> <h2>EXAMPLE</h2>
<p>Use <b>bson_reserve_buffer</b> to write a function that takes a bson_t pointer and reads a file into it directly:</p> 
<pre>#include &lt;stdio.h&gt;
#include &lt;bson/bson.h&gt;
bool
read_into (bson_t *bson, FILE *fp)
{
   uint8_t *buffer;
   long size;
   if (fseek (fp, 0L, SEEK_END) &lt; 0) {
      perror (&quot;Couldn't get file size&quot;);
      return 1;
   }
   size = ftell (fp);
   if (size == EOF) {
      perror (&quot;Couldn't get file size&quot;);
      return 1;
   }
   if (size &gt; INT32_MAX) {
      fprintf (stderr, &quot;File too large\n&quot;);
      return 1;
   }
   /* reserve buffer space - bson is temporarily invalid */
   buffer = bson_reserve_buffer (bson, (uint32_t) size);
   if (!buffer) {
      fprintf (stderr, &quot;Couldn't reserve %ld bytes&quot;, size);
      return false;
   }
   /* read file directly into the buffer */
   rewind (fp);
   if (fread ((void *) buffer, 1, (size_t) size, fp) &lt; (size_t) size) {
      perror (&quot;Couldn't read file&quot;);
      return false;
   }
   return true;
}
int
main ()
{
   FILE *fp;
   char *json;
   /* stack-allocated, initialized bson_t */
   bson_t bson = BSON_INITIALIZER;
   if (!(fp = fopen (&quot;document.bson&quot;, &quot;rb&quot;))) {
      perror (&quot;Couldn't read file&quot;);
      return 1;
   }
   read_into (&amp;bson, fp);
   fclose (fp);
   json = bson_as_canonical_extended_json (&amp;bson, NULL);
   printf (&quot;%s\n&quot;, json);
   bson_free (json);
   bson_destroy (&amp;bson);
   return 0;
}
</pre>
<h2>Author</h2>
<p>MongoDB, Inc</p> <h2>Copyright</h2>
<p>2009-present, MongoDB, Inc.</p>
