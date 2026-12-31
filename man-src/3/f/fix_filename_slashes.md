---

title: "fix_filename_slashes(3)"
name: "fix_filename_slashes"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fix_filename_slashes/"
description: "fix_filename_slashes – Converts all the directory separators to a standard character. Allegro game programming library."
---

<p>fix_filename_slashes – Converts all the directory separators to a standard character. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *fix_filename_slashes(char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Converts all the directory separators in the filename stored in `path' to a standard character. On DOS and Windows platforms, this is a backslash. On most other platforms this is a slash. Example:</p>

<pre>   char buf[200] = &quot;c:/dos\\backup/weirdo\\test&quot;;
   ...
   fix_filename_slashes(buf);
   /* Under DOS we would have c:\dos\backup\weirdo\test.
      Under Unix we would have c:/dos/backup/weirdo/test. */</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `path' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>fix_filename_case</b>(3alleg4), <b>canonicalize_filename</b>(3alleg4)</p>
