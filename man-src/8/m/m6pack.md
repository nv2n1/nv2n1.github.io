---
title: "m6pack(8)"
name: "m6pack"
section: "8"
letter: "m"
url: "/docs/linux/man/8-m6pack/"
description: "m6pack – Attach multiples 6PACK interfaces"
---

<p>m6pack – Attach multiples 6PACK interfaces</p> <h2>SYNOPSIS</h2>
<pre><code>m6pack [-l] [-s speed] [-x n_ptmx] [-v] ttyinterface pty ..</code></pre><h2>DESCRIPTION</h2>
<p><b>m6pack</b> allows multiple 6PACK TNCs sharing the same serial port to be used with the Linux AX.25 kernel software. The AX.25 softare has no support for multiple TNCs sharing the same serial line. The different ports are addressed by encoding the port number in the control byte of every 6pack frame. <b>m6pack</b> watches a serial port, and routes 6pack frames to/from the pseudo ttys. The other side of the pseudo ttys are then attached with <b>spattach</b> as normal.</p>
<p>Statistics about the operation of <b>m6pack</b> may be obtained by sending the SIGUSR1 signal to the running program. On reception of such a signal <b>m6pack</b> will print a set of statistics to the system log if logging has been enabled.</p>
<p>Although mention is made of using pseudo ttys as the last arguments, these devices may be normal serial ports. However <b>m6pack</b> provides no way in which to set their speed, the speed must therefore be set by some other method.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Enables system logging, the default is off.</dd> 
<dt><b>-s speed</b></dt> 
<dd>Set the speed of the serial port.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-x number</b></dt> 
<dd>This option is for Unix98 PTYs. It allocates &quot;number&quot; ptys; their names are written to stdout. When -x is used, the pty arguments are optional.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-spattach/">spattach</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1).</p> <h2>AUTHORS</h2>
<p>I.aki Arenaza EB2EBU &lt;iarenaza@escomposlinux.org&gt;, based in the work by: <br/> Tomi Manninen OH2BNS &lt;oh2bns@sral.fi&gt; <br/> Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt; <br/> Kevin Uhlir N0BEL &lt;kevinu@flochart.com&gt;</p>
