---
title: "nrsdrv(8)"
name: "nrsdrv"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nrsdrv/"
description: "nrsdrv – KISS to NET/ROM serial converter"
---

<p>nrsdrv – KISS to NET/ROM serial converter</p> <h2>SYNOPSIS</h2>
<pre><code>nrsdrv [-f] [-l] [-s speed] [-v] kissdev nrsdev</code></pre><h2>DESCRIPTION</h2>
<p><b>Nrsdrv</b> is a program designed to convert from the KISS protocol to the NET/ROM serial protocol used by real NET/ROM's and TheNet's. The protocols are fairly similar, although the NET/ROM serial protocol does include a one byte checksum which KISS does not.</p>
<p>Typically <b>nrsdrv</b> will be attached to one end of a pseudo-tty of which the other end has been attached to a KISS capable program. The NET/ROM device will probably be a real serial port attached to a TNC or a Hexipus. The full specification of the NET/ROM serial protocol can be found in the original Software 2000 documentation that accompanied NET/ROMs.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-f</b></dt> 
<dd>Flow control enabled for use with a Hexipus, the default is disabled. See the file hexipus.txt in the source distribution for wiring details.  </dd> 
<dt><b>-l</b></dt> 
<dd>Log messages to the system log, the default is not to.</dd> 
<dt><b>-s speed</b></dt> 
<dd>Sets the speed of both interfaces. If no value is specified then no speed will be set.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>BUGS</h2>
<p>None known.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-kill/">kill</a></b>(1), <b><a href="/docs/linux/man/1-stty/">stty</a></b>(1), <b><a href="/docs/linux/man/4-ax25/">ax25</a></b>(4).</p> <h2>AUTHOR</h2>
<p>Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt;</p>
