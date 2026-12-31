---

title: "canonicalize_filename(3)"
name: "canonicalize_filename"
section: "3"
letter: "c"
url: "/docs/linux/man/3-canonicalize_filename/"
description: "canonicalize_filename – Converts any filename into its canonical form. Allegro game programming library."
---

<p>canonicalize_filename – Converts any filename into its canonical form. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *canonicalize_filename(char *dest, const char *filename, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Converts any filename into its canonical form, i.e. the minimal absolute filename describing the same file and fixing incorrect forward/backward slashes for the current platform, storing at most `size' bytes into the `dest' buffer. You can use the same buffer both as input and output because Allegro internally works on a copy of the input before touching `dest'. Example:</p>

<pre>   char buf[256];
   ...
   canonicalize_filename(buf, &quot;~/../s22/..\\t3st///hi.c&quot;,
                         sizeof(buf));
   /* Running this under Unix would
      return: /home/t3st/hi.c */
   </pre><p>Note that this function won't work as expected if the path to canonicalize comes from another platform (eg. a &quot;c:\something&quot; path will canonicalize into something really wrong under Unix: &quot;/current/path/c:/something&quot;).</p><h2>RETURN VALUE</h2>
<p>Returns a copy of the `dest' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>fix_filename_case</b>(3alleg4), <b>fix_filename_slashes</b>(3alleg4)</p>
