---

title: "append_filename(3)"
name: "append_filename"
section: "3"
letter: "a"
url: "/docs/linux/man/3-append_filename/"
description: "append_filename – Concatenates a filename to a path. Allegro game programming library."
---

<p>append_filename – Concatenates a filename to a path. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *append_filename(char *dest, const char *path, const char *filename, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Concatenates the specified filename onto the end of the specified path, storing at most `size' bytes into the `dest' buffer. If `path' doesn't have a trailing path separator, the function will append one if needed. You can use the same buffer both as input and output because Allegro internally works on a copy of the input before touching `dest'. Example:</p>

<pre>   append_filename(buf, &quot;/home/user&quot;,
                   &quot;prog.bin&quot;, sizeof(buf));</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `dest' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>replace_filename</b>(3alleg4)</p>
