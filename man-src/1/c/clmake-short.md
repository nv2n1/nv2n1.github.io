---
title: "clmake-short(1)"
name: "clmake-short"
section: "1"
letter: "c"
url: "/docs/linux/man/1-clmake-short/"
description: "clmake – color wrapper for make(1) and less(1)"
---

<p>clmake – color wrapper for <a href="/docs/linux/man/1-make/">make</a>(1) and <a href="/docs/linux/man/1-less/">less</a>(1)</p> <h2>SYNOPSIS</h2>
<pre><code>clmake [ -f makefile ] [ option ] ... target ...</code></pre><h2>DESCRIPTION</h2>
<p>clmake acts as a wrapper around <a href="/docs/linux/man/1-make/">make</a>(1) to ease reading the output by colorizing it. It also pipes the output to the <b><a href="/docs/linux/man/1-less/">less</a></b>(1) text pager.</p> <h2>OPTIONS</h2>
<p>clmake uses the same command line options as <b><a href="/docs/linux/man/1-make/">make</a></b>(1).</p> <h2>USAGE</h2>
<p>To change a makefile to use clmake, you may change the path at the top which normally reads <b>#!/usr/bin/make</b> to <b>#!/usr/bin/clmake</b>.</p>
<p>Alternately, you may type <b>clmake</b> whenever you would normally type <b>make</b> when compiling programs.</p> <h2>AUTHORS</h2>
<p>Bjarni R. Einarsson is the author of clmake.</p>
<p>This manual page was written for the Debian GNU/Linux distribution because the original program does not have a manual page.</p>
<p>This manual page was written by Joe Wreschnig &lt;piman@sacredchao.net&gt;, for the Debian GNU/Linux system (but may be used by others).</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-make/">make</a></b>(1), <b>colormake</b>(1), <b><a href="/docs/linux/man/1-less/">less</a></b>(1)</p>
