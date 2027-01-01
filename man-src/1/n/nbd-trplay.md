---
title: "nbd-trplay(1)"
name: "nbd-trplay"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbd-trplay/"
description: "nbd-trplay – replay all or parts of an nbd transaction log"
---

<p>nbd-trplay – replay all or parts of an nbd transaction log</p> <h2>SYNOPSIS</h2>
<pre><code>nbd-trplay</code></pre><h2>DESCRIPTION</h2>
<p><b>nbd-trplay</b> replays all or parts of a transaction log produced by <b>nbd-server</b> (specifically by the <b>transactionlog</b> configuration directive with the option <b>datalog</b> <b></b>).</p>
<p>See nbd-trplay --help for the command line parameters.</p> <h2>OUTPUT</h2>
<p>The file updates the image provided via -i.</p> <h2>SEE ALSO</h2>
<p>nbd-server (1).</p> <h2>AUTHOR</h2>
<p>The NBD kernel module and the NBD tools have been written by Pavel Macheck (pavel@ucw.cz).</p>
<p>The kernel module is now maintained by Paul Clements (Paul.Clements@steeleye.com), while the userland tools are maintained by Wouter Verhelst (wouter@debian.org)</p>
<p>This manual page was written by Manfred Spraul (&lt;manfred@de.bosch.com&gt;) for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, version 2, as published by the Free Software Foundation.</p>
