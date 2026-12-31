---

title: "make_absolute_filename(3)"
name: "make_absolute_filename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-make_absolute_filename/"
description: "make_absolute_filename – Makes an absolute filename from a path and relative filename. Allegro game programming library."
---

<p>make_absolute_filename – Makes an absolute filename from a path and relative filename. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *make_absolute_filename(char *dest, const char *path, const char *filename, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Makes an absolute filename from an absolute path and a relative filename, storing at most `size' bytes into the `dest' buffer. This is like calling replace_filename() and then canonicalize_filename(). Example:</p>

<pre>   char buf[256];
   ...
   make_absolute_filename(buf, &quot;/usr/games/&quot;,
                          &quot;../temp.txt&quot;, sizeof(buf));
   /* This would create /usr/temp.txt */</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `dest' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>make_relative_filename</b>(3alleg4), <b>is_relative_filename</b>(3alleg4), <b>replace_filename</b>(3alleg4), <b>canonicalize_filename</b>(3alleg4)</p>
