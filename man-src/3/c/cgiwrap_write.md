---

title: "cgiwrap_write(3)"
name: "cgiwrap_write"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgiwrap_write/"
description: "cgiwrap_write – wrapper for the fwrite(stdout)"
---

<p>cgiwrap_write – wrapper for the fwrite(stdout)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgiwrap.h&gt;
NEOERR *cgiwrap_write (const char *buf, int buf_len);</code></pre><h2>ARGUMENTS</h2>
<p>buf - a character buffer <br/> buf_len - the length of the buffer in buf</p>
 <h2>DESCRIPTION</h2>
<p>cgiwrap_write is the block data output function for cgiwrap that replaces fwrite(stdout) in regular CGIs</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgiwrap_iterenv/">cgiwrap_iterenv</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_putenv/">cgiwrap_putenv</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_init_emu/">cgiwrap_init_emu</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_writef/">cgiwrap_writef</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_init_std/">cgiwrap_init_std</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_writevf/">cgiwrap_writevf</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_read/">cgiwrap_read</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_write/">cgiwrap_write</a></b>(3), <b>cgiwrap_getenv</b></p>
