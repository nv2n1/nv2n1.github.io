---
title: "pack_fopen_chunk(3)"
name: "pack_fopen_chunk"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fopen_chunk/"
description: "pack_fopen_chunk – Opens a sub-chunk of a file. Allegro game programming library."
---

<p>pack_fopen_chunk – Opens a sub-chunk of a file. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
PACKFILE *pack_fopen_chunk(PACKFILE *f, int pack);</code></pre><h2>DESCRIPTION</h2>
<p>Opens a sub-chunk of a file. Chunks are primarily intended for use by the datafile code, but they may also be useful for your own file routines. A chunk provides a logical view of part of a file, which can be compressed as an individual entity and will automatically insert and check length counts to prevent reading past the end of the chunk. The PACKFILE parameter is a previously opened file, and `pack' is a boolean parameter which will turn compression on for the sub-chunk if it is non-zero. Example:</p>

<pre>   PACKFILE *output = pack_fopen(&quot;out.raw&quot;, &quot;w!&quot;);
   ...
   /* Create a sub-chunk with compression. */
   output = pack_fopen_chunk(output, 1);
   if (!output)
      abort_on_error(&quot;Error saving data!&quot;);
   /* Write some data to the sub-chunk. */
   ...
   /* Close the sub-chunk, recovering parent file. */
   output = pack_fclose_chunk(output);
   </pre><p>The data written to the chunk will be prefixed with two length counts (32-bit, a.k.a. big-endian). For uncompressed chunks these will both be set to the size of the data in the chunk. For compressed chunks (created by setting the `pack' flag), the first length will be the raw size of the chunk, and the second will be the negative size of the uncompressed data.</p><p>To read the chunk, use the following code:</p>

<pre>   PACKFILE *input = pack_fopen(&quot;out.raw&quot;, &quot;rp&quot;);
   ...
   input = pack_fopen_chunk(input, 1);
   /* Read data from the sub-chunk and close it. */
   ...
   input = pack_fclose_chunk(input);
   </pre><p>This sequence will read the length counts created when the chunk was written, and automatically decompress the contents of the chunk if it was compressed. The length will also be used to prevent reading past the end of the chunk (Allegro will return EOF if you attempt this), and to automatically skip past any unread chunk data when you call pack_fclose_chunk().</p><p>Chunks can be nested inside each other by making repeated calls to pack_fopen_chunk(). When writing a file, the compression status is inherited from the parent file, so you only need to set the pack flag if the parent is not compressed but you want to pack the chunk data. If the parent file is already open in packed mode, setting the pack flag will result in data being compressed twice: once as it is written to the chunk, and again as the chunk passes it on to the parent file.</p> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the sub-chunked PACKFILE, or NULL if there was some error (eg. you are using a custom PACKFILE vtable).</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fclose_chunk</b>(3alleg4), <b>pack_fopen</b>(3alleg4)</p>
