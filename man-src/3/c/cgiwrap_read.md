---

title: "cgiwrap_read(3)"
name: "cgiwrap_read"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cgiwrap_read/"
description: "cgiwrap_read – cgiwrap input function"
---

<p>cgiwrap_read – cgiwrap input function</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;cgi/cgiwrap.h&gt;
void cgiwrap_read (char *buf, int buf_len, int *read_len);</code></pre><h2>ARGUMENTS</h2>
<p>buf - a pre-allocated buffer to read the data into <br/> buf_len - the size of the pre-allocated buffer</p>
 <h2>DESCRIPTION</h2>
<p>cgiwrap_read is used to read incoming data from the client, usually from a POST or PUT HTTP request. It wraps the part of fread(stdin).</p>
 <h2>RETURN VALUE</h2>
<p>read_len - the number of bytes read into buf</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/3-cgiwrap_iterenv/">cgiwrap_iterenv</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_putenv/">cgiwrap_putenv</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_init_emu/">cgiwrap_init_emu</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_writef/">cgiwrap_writef</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_init_std/">cgiwrap_init_std</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_writevf/">cgiwrap_writevf</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_read/">cgiwrap_read</a></b>(3), <b><a href="/docs/linux/man/3-cgiwrap_write/">cgiwrap_write</a></b>(3), <b>cgiwrap_getenv</b></p>
