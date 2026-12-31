---
title: "pack_fseek(3)"
name: "pack_fseek"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fseek/"
description: "pack_fseek – Seeks inside a stream. Allegro game programming library."
---

<p>pack_fseek – Seeks inside a stream. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int pack_fseek(PACKFILE *f, int offset);</code></pre><h2>DESCRIPTION</h2>
<p>Moves the position indicator of the stream `f'. Unlike the standard fseek() function, this only supports forward movements relative to the current position and in read-only streams, so don't use negative offsets. Note that seeking is very slow when reading compressed files, and so should be avoided unless you are sure that the file is not compressed. Example:</p>

<pre>   input_file = pack_fopen(&quot;data.bin&quot;, &quot;r&quot;);
   if (!input_file)
      abort_on_error(&quot;Couldn't open binary data!&quot;);
   /* Skip some useless header before reading data. */
   pack_fseek(input_file, 32);</pre> <h2>RETURN VALUE</h2>
<p>Returns zero on success or a negative number on error, storing the error code in `errno'.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>expackf</b>(3alleg4)</p>
