---

title: "fix_filename_case(3)"
name: "fix_filename_case"
section: "3"
letter: "f"
url: "/docs/linux/man/3-fix_filename_case/"
description: "fix_filename_case – Converts a filename to a standardised case. Allegro game programming library."
---

<p>fix_filename_case – Converts a filename to a standardised case. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *fix_filename_case(char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Converts the filename stored in `path' to a standardised case. On DOS platforms, they will be entirely uppercase. On other platforms this function doesn't do anything. Example:</p>

<pre>   get_executable_name(name, sizeof(name));
   fix_filename_case(name);
   allegro_message(&quot;Running `%s'\n&quot;, name);</pre> <h2>RETURN VALUE</h2>
<p>Returns a copy of the `path' parameter.</p>
 <h2>SEE ALSO</h2>
<p><b>fix_filename_slashes</b>(3alleg4), <b>canonicalize_filename</b>(3alleg4)</p>
