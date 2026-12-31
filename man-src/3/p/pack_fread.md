---
title: "pack_fread(3)"
name: "pack_fread"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fread/"
description: "pack_fread – Reads n bytes from the stream. Allegro game programming library."
---

<p>pack_fread – Reads n bytes from the stream. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
long pack_fread(void *p, long n, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Reads `n' bytes from the stream `f', storing them at the memory location pointed to by `p'. Example:</p>

<pre>   unsigned char buf[256];
   ...
   if (pack_fread(buf, 256, input_file) != 256)
      abort_on_error(&quot;Truncated input file!&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns the number of bytes read, which will be less than `n' if EOF is reached or an error occurs. Error codes are stored in errno.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>pack_feof</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
