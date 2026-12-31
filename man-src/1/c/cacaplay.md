---

title: "cacaplay(1)"
name: "cacaplay"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cacaplay/"
description: "cacaplay – play libcaca files"
---

<p>cacaplay – play libcaca files</p> <h2>SYNOPSIS</h2>
<pre><code>cacaplay [FILE]</code></pre><h2>DESCRIPTION</h2>
<p><b>cacaplay</b> plays libcaca animation files. These files can be created by any libcaca program by setting the <b>CACA_DRIVER</b> environment variable to <b>raw</b> and storing the program's standard output.</p>
<p>If no file argument is provided or '-' is used, <b>cacaplay</b> will read its data from the standard input.</p> <h2>EXAMPLES</h2>
<p>cacaplay file.caca</p>
<p>CACA_DRIVER=raw CACA_GEOMETRY=80x32 cacademo | cacaplay</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cacaserver/">cacaserver</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
