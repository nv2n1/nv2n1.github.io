---
title: "axwrapper(8)"
name: "axwrapper"
section: "8"
letter: "a"
url: "/docs/linux/man/8-axwrapper/"
description: "axwrapper – Run non-ax.25-aware programs from ax25d"
---

<p>axwrapper – Run non-ax.25-aware programs from ax25d</p> <h2>SYNOPSIS</h2>
<pre><code>axwrapper [ -p paclen ] server-program argv[0] ...</code></pre><h2>DESCRIPTION</h2>
<p><b>Axwrapper</b> first creates a pipe and then forks and execs the program &lt;server-program&gt; with arguments given at the axwrapper command line. The argv[0] argument is mandatory; further arguments are optional. The parent process then sits and waits for any I/O to and from the user and converts any carriage return characters from the user to line feeds and any line feeds from the program to carriage returns. This is useful when starting non-AX.25-aware programs from ax25d.</p> <h2>OPTIONS</h2>
<p><b>-c paclen</b></p>
<dl> 
 
<dd>Specify a the size of the output buffer. The default length is 256 bytes.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>ax25</b>(8) <b>ax25.conf</b>(5)</p> <h2>AUTHOR</h2>
<p>Tomi Manninen OH2BNS &lt;oh2bns@sral.fi&gt;</p>
