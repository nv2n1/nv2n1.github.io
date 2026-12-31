---

title: "nbd-trdump(1)"
name: "nbd-trdump"
section: "1"
letter: "n"
url: "/docs/linux/man/1-nbd-trdump/"
description: "nbd-trdump – translate an nbd transaction log into human readable form"
---

<p>nbd-trdump – translate an nbd transaction log into human readable form</p> <h2>SYNOPSIS</h2>
<pre><code>nbd-trdump</code></pre><h2>DESCRIPTION</h2>
<p><b>nbd-trdump</b> translates a transaction log produced by <b>nbd-server</b> (specifically by the <b>transactionlog</b> configuration directive) into human readable form.</p>
<p>The command acts as a traditional UNIX filter, i.e. the transaction log must be supplied on standard input, and the human readable output is sent to standard output.</p> <h2>OUTPUT</h2>
<p>The following may be output:</p>
<dl> 
<dt><b>&gt;</b></dt> 
<dd>A request packet sent from the client to the server.</dd> 
<dt><b>&lt;</b></dt> 
<dd>A reply packet sent from the server to the client.</dd> 
<dt><b>&lt;S</b></dt> 
<dd>A structured reply packet sent from the server to the client.</dd> 
<dt><b>H</b></dt> 
<dd>The cookie of the packet. Note: previous versions of this man page (and the NBD spec) referred to the cookie as the &quot;handle&quot;.</dd> 
<dt><b>C</b></dt> 
<dd>The command sent.</dd> 
<dt><b>O</b></dt> 
<dd>The offet from the start of the disk.</dd> 
<dt><b>L</b></dt> 
<dd>The length of data.</dd> 
<dt><b>E</b></dt> 
<dd>The error returned.</dd> 
<dt><b>T</b></dt> 
<dd>The type of the structured reply message.</dd> 
<dt><b>F</b></dt> 
<dd>The flags on the structured reply message.</dd>
</dl> <h2>SEE ALSO</h2>
<p>nbd-server (1).</p> <h2>AUTHOR</h2>
<p>The NBD kernel module and the NBD tools have been written by Pavel Macheck (pavel@ucw.cz).</p>
<p>The kernel module is now maintained by Paul Clements (Paul.Clements@steeleye.com), while the userland tools are maintained by Wouter Verhelst (wouter@debian.org)</p>
<p>This manual page was written by Wouter Verhelst (&lt;wouter@debian.org&gt;) for the Debian GNU/Linux system (but may be used by others). Permission is granted to copy, distribute and/or modify this document under the terms of the GNU General Public License, version 2, as published by the Free Software Foundation.</p>
