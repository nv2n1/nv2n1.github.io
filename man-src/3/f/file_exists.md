---

title: "file_exists(3)"
name: "file_exists"
section: "3"
letter: "f"
url: "/docs/linux/man/3-file_exists/"
description: "file_exists – Tells if a file exists. Allegro game programming library."
---

<p>file_exists – Tells if a file exists. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
int file_exists(const char *filename, int attrib, int *aret);</code></pre><h2>DESCRIPTION</h2>
<p>Checks whether a file matching the given name and attributes (see beginning of this chapter) exists. If `aret' is not NULL, it will be set to the attributes of the matching file. Example:</p>

<pre>   /* Check for a normal file. */
   if (file_exists(&quot;franken.dat&quot;, 0, NULL))
      allegro_message(&quot;It is alive!\n&quot;);</pre> <h2>RETURN VALUE</h2>
<p>Returns non-zero if the file exists, or zero if it doesn't or the specified attributes mask it out.</p>
 <h2>SEE ALSO</h2>
<p><b>exists</b>(3alleg4), <b>file_size_ex</b>(3alleg4), <b>file_time</b>(3alleg4)</p>
