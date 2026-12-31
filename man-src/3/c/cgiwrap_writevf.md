---

title: "cgiwrap_writevf(3)"
name: "cgiwrap_writevf"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgiwrap_writevf/"
description: "cgiwrap_writevf – a wrapper for vprintf"
---

<p>cgiwrap_writevf – a wrapper for vprintf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgiwrap.h&gt;
NEOERR *cgiwrap_writevf (const char *fmt, va_list ap);</code></pre><h2>ARGUMENTS</h2>
<p>fmt - standard printf fmt string <br/> ap - stdarg argument pointer</p>
 <h2>DESCRIPTION</h2>
<p>cgiwrap_writevf is the formatted output command that replaces vprintf or fvprintf(stdout) in a standard CGI It is also used by cgiwrap_writef (the actual wrapped function is a v type function)</p>
 <h2>RETURN VALUE</h2>
<p>None</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgiwrap_iterenv/">cgiwrap_iterenv</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_putenv/">cgiwrap_putenv</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_init_emu/">cgiwrap_init_emu</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_writef/">cgiwrap_writef</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_init_std/">cgiwrap_init_std</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_writevf/">cgiwrap_writevf</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_read/">cgiwrap_read</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_write/">cgiwrap_write</a></b>(3), <b>cgiwrap_getenv</b></p>
