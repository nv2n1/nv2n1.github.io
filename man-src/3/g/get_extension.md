---

title: "get_extension(3)"
name: "get_extension"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_extension/"
description: "get_extension – Returns a pointer to the extension of a filename. Allegro game programming library."
---

<p>get_extension – Returns a pointer to the extension of a filename. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *get_extension(const char *filename);</code></pre><h2>DESCRIPTION</h2>
<p>Finds out the extension of the filename (with or without path information). Example:</p>

<pre>   get_executable_name(name, sizeof(name));
   allegro_message(&quot;The binary has the extension `%s'\n&quot;,
                   get_extension(name));</pre> <h2>RETURN VALUE</h2>
<p>Returns a pointer to the portion of `filename' where the extension starts, or a pointer to the trailing null character if there is no filename or it doesn't have extension.</p>
 <h2>SEE ALSO</h2>
<p><b>get_filename</b>(3alleg4), <b>put_backslash</b>(3alleg4), <b>replace_extension</b>(3alleg4)</p>
