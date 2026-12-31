---

title: "make_relative_filename(3)"
name: "make_relative_filename"
section: "3"
letter: "m"
url: "/docs/linux/man/3-make_relative_filename/"
description: "make_relative_filename – Tries to make a relative filename from absolute path and filename. Allegro game programming library."
---

<p>make_relative_filename – Tries to make a relative filename from absolute path and filename. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *make_relative_filename(char *dest, const char *path, const char *filename, int size);</code></pre><h2>DESCRIPTION</h2>
<p>Attempts to make a relative filename from an absolute path and an absolute filename, storing at most `size' bytes into the `dest' buffer. This function won't work if the paths are not canonical under the current platform (see canonicalize_filename()). Also, `dest' cannot be used as input value for `path' or `filename'. Example:</p>

<pre>   char base[] = &quot;/long/absolute/path/program.exe&quot;;
   char user_input[] = &quot;/nice/and/short.txt&quot;;
   ...
   make_relative_filename(buf, base, user_input, sizeof(buf));
   /* Under Unix buf would contain:
      ../../../nice/and/short.txt */</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `dest' parameter if it succeeds or NULL if it fails (eg. under DOS, one path starts with &quot;C:\&quot; and another with &quot;A:\&quot;).</p>
 <h2>SEE ALSO</h2>
<p><b>make_absolute_filename</b>(3alleg4), <b>is_relative_filename</b>(3alleg4), <b>canonicalize_filename</b>(3alleg4)</p>
