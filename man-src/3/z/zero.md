---
title: "zero(3)"
name: "zero"
section: "3"
letter: "z"
url: "/docs/linux/man/3-zero/"
description: "zero – Create and manipulate zero channels"
---

<p>zero – Create and manipulate zero channels</p> <h2>SYNOPSIS</h2>
<p>package require Tcl</p><p>package require memchan</p><p>zero</p><pre><code></code></pre><h2>DESCRIPTION</h2>
<p>The command described here is only available in a not-yet released version of the package. Use the CVS to get the sources.</p>
<dl> 
<dt><b>zero</b></dt> 
<dd>creates a zero channel which absorbs everything written into it. Reading from a zero channel will return the requested number of null bytes. These channels are essentially Tcl-specific variants of the zero device for unixoid operating systems (/dev/zero). Transferring the generated channel between interpreters is possible but does not make much sense.</dd>
</dl> <h2>OPTIONS</h2>
<p>Memory channels created by <b>zero</b> provide one additional option to set or query.</p>
<dl> 
<dt><i>-delay ?milliseconds?</i></dt> 
<dd>A <b>zero</b> channel is always writable and readable. This means that all <b>fileevent</b>-handlers will fire continuously. To avoid starvation of other event sources the events raised by this channel type have a configurable delay. This option is set in milliseconds and defaults to 5.</dd>
</dl> <h2>SEE ALSO</h2>
<p>fifo, fifo2, memchan, null, random</p> <h2>KEYWORDS</h2>
<p>channel, i/o, in-memory channel, null, zero</p> <h2>COPYRIGHT</h2>
<pre>Copyright (c) 2004 Pat Thoyts &lt;patthoyts@users.sourceforge.net&gt;
</pre>
