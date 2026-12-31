---
title: "kissnetd(8)"
name: "kissnetd"
section: "8"
letter: "k"
url: "/docs/linux/man/8-kissnetd/"
description: "kissnetd – Create a virtual network."
---

<p>kissnetd – Create a virtual network.</p> <h2>SYNOPSIS</h2>
<pre><code>kissnetd [-f size] [-v] [-p &lt;num&gt; | tty... ]</code></pre><h2>DESCRIPTION</h2>
<p><b>Kissnetd</b> allows the creation of a virtual network of AX.25 systems that use the KISS protocol. Each tty named on the command line is opened and any KISS frames received on tty is copied to the other ttys. This allows a number of AX.25 systems to share the same packets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-p num</b></dt> 
<dd>Automatically allocate num Unix98 slave pty's via /dev/ptmx. These are written to stdout and could be parsed by your startup scripts. &quot;kissnetd -p 3&quot; is a comfortable alternative to &quot;kissnetd /dev/ptmx /dev/ptmx /dev/ptmx&quot;.</dd> 
<dt><b>-f size</b></dt> 
<dd>This sets the maximum KISS frame size that the program will handle. The default is 512 bytes which will be adequate under most circumstances.</dd> 
<dt><b>-v</b></dt> 
<dd>Enables verbose mode, tracing of data passed is sent to standard output.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8), <b><a href="/docs/linux/man/8-kissparms/">kissparms</a></b>(8), <b><a href="/docs/linux/man/8-mkiss/">mkiss</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Frederic Rible F1OAT &lt;frible@teaser.fr&gt;</p>
