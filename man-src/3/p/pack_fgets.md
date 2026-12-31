---
title: "pack_fgets(3)"
name: "pack_fgets"
section: "3"
letter: "p"
url: "/docs/linux/man/3-pack_fgets/"
description: "pack_fgets – Reads a line from the stream. Allegro game programming library."
---

<p>pack_fgets – Reads a line from the stream. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *pack_fgets(char *p, int max, PACKFILE *f);</code></pre><h2>DESCRIPTION</h2>
<p>Reads a line from the stream `f', storing it at location pointed to by `p'. Stops when a linefeed is encountered, or `max' bytes have been read. The end of line is handled by detecting the right combination of characters for the platform. This supports CR-LF (DOS/Windows), LF (Unix), and CR (Mac) formats. However, the trailing carriage return is not included in the returned string, in order to provide easy code portability across platforms. If you need the carriage return, use pack_fread() and/or pack_getc() instead.</p>
<p>Note: This function internally may make calls to pack_ungetc, so you cannot use pack_ungetc directly afterwards.</p>
<p>Example:</p>

<pre>   char buf[256];
   ...
   while (pack_fgets(buf, sizeof(buf), input_file)) {
      /* Process input line. */
   }
   fclose(input_file);</pre> <h2>RETURN VALUE</h2>
<p>Returns the pointer `p' on success, or NULL on error.</p>
 <h2>SEE ALSO</h2>
<p><b>pack_fopen</b>(3alleg4), <b>pack_fopen_chunk</b>(3alleg4), <b>pack_fread</b>(3alleg4), <b>pack_getc</b>(3alleg4), <b>pack_ungetc</b>(3alleg4)</p>
