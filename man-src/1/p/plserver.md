---

title: "plserver(1)"
name: "plserver"
section: "1"
letter: "p"
url: "/docs/linux/man/1-plserver/"
description: "plserver – PLplot graphics server"
---

<p>plserver – PLplot graphics server</p> <h2>SYNOPSIS</h2>
<pre><code>plserver [args]</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>plserver</b>, command.</p>
<p><b>plserver</b> is just a front-end to the pltkMain() function. Structured along the preferred lines for extended wish'es. It typically runs as a child process from the PLplot TK driver to render output. Can use either TK send or Tcl-DP RPC for communication, depending on how it is invoked.</p>
<p>Note that plserver can be used the same way as wish or dpwish, as it contains the functionality of each of these (except the -notk Tcl-DP command-line option is not supported).</p> <h2>SEE ALSO</h2>
<p>See /usr/share/doc/plplot/plplot.ps.gz for more details.</p> <h2>AUTHOR</h2>
<p>This manual page was written by Rafael Laboissiere &lt;rafael@debian.org&gt;.</p>
