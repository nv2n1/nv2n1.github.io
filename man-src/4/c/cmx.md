---
title: "cmx(4)"
name: "cmx"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cmx/"
description: "cmx – Omnikey CardMan 4040 smartcard reader device driver"
---

<p><code>cmx</code> – Omnikey CardMan 4040 smartcard reader device driver</p> <h2>SYNOPSIS</h2>
<pre><code>device cmx</code></pre><h2>DEPRECATION NOTICE</h2>
<p>This driver is scheduled for removal prior to the release of FreeBSD 13.0</p> <h2>DESCRIPTION</h2>
<p>The <code>cmx</code> driver provides support for the PCCARD based <i>Omnikey CardMan 4040</i> smartcard reader. The driver provides a character device special file based <i>Chip/Smart Card Interface Devices (CCID)</i> interface. The driver implements what the vendor calls the <i>Synchronous API</i> onto the smartcard reader device.</p>
<p>Reading and writing is synchronous, meaning that a call to <a href="/docs/linux/man/2-write/">write</a>(2) directly corresponds to a complete CCID command sent to the device, while the following <a href="/docs/linux/man/2-read/">read</a>(2) will return the complete answer from the reader. There is no support for partial reads or writes. There is no upper limit on CCID request or response sizes, but the complete CCID request must be sent to the driver in <a href="/docs/linux/man/2-write/">write</a>(2) and the complete CCID response must fit into the buffer supplied to <a href="/docs/linux/man/2-read/">read</a>(2).</p>
<p>Non-blocking I/O, <a href="/docs/linux/man/2-select/">select</a>(2) and <a href="/docs/linux/man/2-poll/">poll</a>(2) are supported and work as expected. An open file descriptor will always be ready for writing, but only ready for reading if the device indicates that it has data available.</p> <h2>FILES</h2>
<dl> 
<dt>/dev/cmx<b>n</b></dt> 
<dd>Character device special file.</dd> 
<dt>/usr/ports/security/openct</dt> 
<dd>OpenCT, a userspace smartcard daemon containing a <i>CCID</i> driver which directly supports <code>cmx</code> devices.</dd>
</dl> <h2>COMPATIBILITY</h2>
<p>Userland smartcard code written for the vendor's Linux drivers should work with the <code>cmx</code> driver without modification.</p> <h2>SEE ALSO</h2>
<p>pccard(4)</p> <h2>HISTORY</h2>
<p>The <code>cmx</code> driver first appeared in FreeBSD 7.1.</p> <h2>AUTHORS</h2>
<p>The <code>cmx</code> driver was written by Daniel Roethlisberger &lt;<a href="mailto:daniel@roe.ch">daniel@roe.ch</a>&gt;, originally based on the Linux driver v1.1.0 by Omnikey GmbH <a href="www.omnikey.com">www.omnikey.com</a>. Early testing and bug fixes by Marcin Cieslak &lt;<a href="mailto:saper@system.pl">saper@system.pl</a>&gt;.</p> <h2>BUGS</h2>
<p>The way the <code>cmx</code> driver talks to the CardMan 4040 is a bit rough. Due to the complete lack of hardware documentation other than vendor drivers for other operating systems, the gory details of the device's I/O registers are not understood very well. There may be error conditions which can only be solved by physically reinserting the reader.</p>
