---

title: "cacaserver(1)"
name: "cacaserver"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cacaserver/"
description: "cacaserver – telnet server for libcaca"
---

<p>cacaserver – telnet server for libcaca</p> <h2>SYNOPSIS</h2>
<pre><code>cacaserver</code></pre><h2>DESCRIPTION</h2>
<p><b>cacaserver</b> reads libcaca animation files in its standard input and serves them as ANSI art on network port 51914. These animations can be created by any libcaca program by setting the <b>CACA_DRIVER</b> environment variable to <b>raw</b> and piping the program's standard output to <b>cacaserver.</b></p>
<p>Clients can then connect to port 51914 using <b>telnet</b> or <b>netcat</b> to see the output.</p> <h2>EXAMPLE</h2>
<p>CACA_DRIVER=raw cacademo | cacaserver</p>
<p>telnet localhost 51914</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-cacaplay/">cacaplay</a>(1)</p> <h2>AUTHOR</h2>
<p>This manual page was written by Sam Hocevar &lt;sam@hocevar.net&gt;.</p>
