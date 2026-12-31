---
title: "replace_filename(3)"
name: "replace_filename"
section: "3"
letter: "r"
url: "/docs/linux/man/3-replace_filename/"
description: "replace_filename – Replaces path+filename with a new filename tail. Allegro game programming library."
---

<p>replace_filename – Replaces path+filename with a new filename tail. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *replace_filename(char *dest, const char *path, const char *filename, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Replaces the specified path+filename with a new filename tail, storing at most `size' bytes into the `dest' buffer. You can use the same buffer both as input and output because Allegro internally works on a copy of the input before touching `dest'. Example:</p>

<pre>   char name[200];
   ...
   get_executable_name(name, sizeof(name));
   replace_filename(name, name, &quot;sound.dat&quot;, sizeof(name));</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `dest' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>get_filename</b>(3alleg4), <b>replace_extension</b>(3alleg4), <b>append_filename</b>(3alleg4)</p>
