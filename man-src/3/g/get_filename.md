---

title: "get_filename(3)"
name: "get_filename"
section: "3"
letter: "g"
url: "/docs/linux/man/3-get_filename/"
description: "get_filename – Returns a pointer to the filename portion of a path. Allegro game programming library."
---

<p>get_filename – Returns a pointer to the filename portion of a path. Allegro game programming library.</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;allegro.h&gt;
char *get_filename(const char *path);</code></pre><h2>DESCRIPTION</h2>
<p>Finds out the filename portion of a completely specified file path. Both `\' and `/' are recognized as directory separators under DOS and Windows. However, only `/' is recognized as directory separator under other platforms. Example:</p>

<pre>   get_executable_name(name, sizeof(name));
   allegro_message(&quot;Running `%s'\n&quot;, get_filename(name));
   </pre><p>Note that Allegro won't perform any IO operations during the verification. This means that if you have `/a/path/like/this/', which doesn't have a filename, the function will return a pointer to the trailing null character. However, if you have `/a/path/like/this', Allegro will return a pointer to `this', even if it is a valid directory.</p><h2>RETURN VALUE</h2>
<p>Returns a pointer to the portion of `path' where the filename starts, or the beginning of `path' if no valid filename is found (eg. you are processing a path with backslashes under Unix).</p>
 <h2>SEE ALSO</h2>
<p><b>get_extension</b>(3alleg4), <b>put_backslash</b>(3alleg4), <b>replace_filename</b>(3alleg4), <b>exmidi</b>(3alleg4)</p>
