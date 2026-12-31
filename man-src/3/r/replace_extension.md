---
title: "replace_extension(3)"
name: "replace_extension"
section: "3"
letter: "r"
url: "/docs/linux/man/3-replace_extension/"
description: "replace_extension – Replaces filename+extension with a new extension tail. Allegro game programming library."
---

<p>replace_extension – Replaces filename+extension with a new extension tail. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *replace_extension(char *dest, const char *filename, const char *ext, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Replaces the specified filename+extension with a new extension tail, storing at most `size' bytes into the `dest' buffer. If the filename doesn't have any extension at all, `ext' will be appended to it, adding a dot character if needed. You can use the same buffer both as input and output because Allegro internally works on a copy of the input before touching `dest'. Example:</p>

<pre>   replace_extension(buf, &quot;C:\\game\\prog.exe&quot;,
                     &quot;dat&quot;, sizeof(buf));</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `dest' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>get_extension</b>(3alleg4), <b>replace_filename</b>(3alleg4)</p>
