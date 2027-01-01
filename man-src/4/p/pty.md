---
title: "pty(4)"
name: "pty"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pty/"
description: "pty – old-style compatibility pseudo-terminal driver"
---

<p><code>pty</code> – old-style compatibility pseudo-terminal driver</p> <h2>SYNOPSIS</h2>
<pre><code>device pty</code></pre><h2>DESCRIPTION</h2>
<p>The <code>pty</code> driver provides support for the traditional BSD naming scheme that was used for accessing pseudo-terminals before it was replaced by <a href="/docs/linux/man/4-pts/">pts</a>(4). This traditional naming is still used in Linux. When the device /dev/ptyXX is being opened, a new terminal shall be created with the <a href="/docs/linux/man/4-pts/">pts</a>(4) driver. A device node for this terminal shall be created, which has the name /dev/ttyXX.</p>
<p>The <code>pty</code> driver also provides a cloning System V /dev/ptmx device.</p>
<p>New code should not try to allocate pseudo-terminals using this interface. It is only provided for compatibility with older C libraries that tried to open such devices when <a href="/docs/linux/man/2-posix_openpt/">posix_openpt</a>(2) was being called, and for running Linux binaries.</p> <h2>FILES</h2>
<p>The BSD-style compatibility pseudo-terminal driver uses the following device names:</p>
<dl> 
<dt>/dev/pty[l-sL-S][0-9a-v]</dt> 
<dd>Pseudo-terminal master devices.</dd> 
<dt>/dev/tty[l-sL-S][0-9a-v]</dt> 
<dd>Pseudo-terminal slave devices.</dd> 
<dt>/dev/ptmx</dt> 
<dd>Control device, returns a file descriptor to a new master pseudo-terminal when opened.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<p>None.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-posix_openpt/">posix_openpt</a>(2), <a href="/docs/linux/man/4-pts/">pts</a>(4), <a href="/docs/linux/man/4-tty/">tty</a>(4)</p> <h2>HISTORY</h2>
<p>A pseudo-terminal driver appeared in 4.2BSD.</p> <h2>BUGS</h2>
<p>Unlike previous implementations, the master and slave device nodes are destroyed when the PTY becomes unused. A call to <a href="/docs/linux/man/2-stat/">stat</a>(2) on a nonexistent master device will already cause a new master device node to be created. The master device can only be destroyed by opening and closing it.</p>
<p>The <code>pty</code> driver cannot be unloaded, because it cannot determine if it is being used.</p>
