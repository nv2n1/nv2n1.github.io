---

title: "librsync(3)"
name: "librsync"
section: "3"
letter: "l"
url: "/docs/linux/man/3-librsync/"
description: "librsync – library for delta compression of streams"
---

<p>librsync – library for delta compression of streams</p> <h2>SYNOPSYS</h2><p> #include <b>&lt;stdio.h&gt;</b> <br/> #include <b>&lt;stdlib.h&gt;</b> <br/> #include <b>&lt;librsync.h&gt;</b></p>
<p> <br/> cc ... <b>-lrsync</b></p>
 <h2>DESCRIPTION</h2>
<p>The <b>librsync</b> library implements network delta-compression of streams and files. The algorithm is similar to that used in the <b><a href="/docs/linux/man/1-rsync/">rsync</a>(1)</b> and <b>xdelta(2)</b> programs, but specialized for transfer of arbitrary-length octet streams. Unlike most diff programs, <b>librsync</b> does not require access to both of the files on the same machine, but rather only a short ``signature'' of the old file and the complete contents of the new file.</p>
<p>The canonical use of <b>librsync</b> is in the <b>rproxy(8)</b> reference implementation of the <i>rsync</i> proposed extension to HTTP. It may be useful to other programs which wish to do delta-compression in HTTP, or within their own protocol. There are HTTP-specific utility functions within <b>librsync</b>, but they need not be used.</p>
<p>A number of tools such as <b><a href="/docs/linux/man/1-rdiff/">rdiff</a>(1)</b> provide command-line and scriptable access to rsync functions.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-rdiff/">rdiff</a></b>(1)</p>
<p><i>rdiff and librsync Manual</i></p>
<p><i>http://rproxy.sourceforge.net/</i> or <i>http://linuxcare.com.au/rproxy/</i>.</p>
<p><i>draft-pool-rsync</i></p> <h2>BUGS</h2>
<p>The rsync protocol is still evolving. There may be bugs in the implementation. The interface may change in the future, but it is becoming more stable.</p>
<p>Many routines will panic in case of error rather than returning an error code to the caller. Patches to fix this are welcome, but at the current state of development aborting seems as useful as trusting to possibly-incomplete checking in the client.</p> <h2>AUTHOR</h2>
<p>Martin Pool &lt;mbp@sourcefrog.net&gt;, with Andrew Tridgell &lt;tridge@samba.org&gt;.</p>
<p>rdiff development has been supported by Linuxcare, Inc and VA Linux Systems.</p>
