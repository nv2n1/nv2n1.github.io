---
title: "mkiss(8)"
name: "mkiss"
section: "8"
letter: "m"
url: "/docs/linux/man/8-mkiss/"
description: "mkiss – Attach a multi KISS interface"
---

<p>mkiss – Attach a multi KISS interface</p> <h2>SYNOPSIS</h2>
<pre><code>mkiss [-c] [-f] [-h] [-l] [-s speed] [-p pollrate] [-v] [-x n_ptmx] ttyinterface pty ..</code></pre><h2>DESCRIPTION</h2>
<p><b>Mkiss</b> allows dual port TNCs or multiple TNCs sharing the same serial port to be used with the Linux AX.25 kernel software. The AX.25 software has no support for dual port TNCs or multiple TNCs charing the same serial line. The different ports are addressed by encoding the port number in the control byte of every kiss frame. <b>Mkiss</b> watches a serial port, and routes kiss frames to/from the pseudo ttys. The other side of the pseudo ttys are then attached with <b>kissattach</b> as normal.</p>
<p>Statistics about the operation of <b>mkiss</b> may be obtained by sending the SIGUSR1 signal to the running program. On reception of such a signal <b>mkiss</b> will print a set of statistics to the system log if logging has been enabled.</p>
<p>Although mention is made of using pseudo ttys as the last arguments, these devices may be normal serial ports. However <b>mkiss</b> provides no way in which to set their speed, the speed must therefore be set by some other method.</p>
<p>If the pty argument is &quot;/dev/ptmx&quot;, then Unix98 behaviour will automatically take effect. With Unix98 pty's, the slave pty name could not be forseen. That's why mkiss will print the corresponding slave pty name as a separate line on stdout.</p>
<p>If the pty name is the special name &quot;none&quot;, no pty is opened. This is useful if you have multiport tnc like the KPC-9612 on i.e. /dev/ttyUSB0 and you only like to handle packets for the second port. The KPC has no option to configure the second tnc to listen on kiss port number 0. Thus, if you like to send all frames from the pty to the kiss port number 1, we need to tell mkiss to tag them for port number 1. This is done by &quot;mkiss /dev/ttyUSB0 none /dev/ptmx&quot;. Frames received with port number 0 are discarded.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-c</b></dt> 
<dd>This enables a one-byte checksum on each incoming and outgoing KISS frame on the serial port. This checksum is used by G8BPQ KISS roms to maintain the integrity of KISS frames.</dd> 
<dt><b>-f</b></dt> 
<dd>This enables a 16-bit checksum on each incoming and outgoing KISS frame on the serial port. This checksum is used by Flexnet Node and BayCom Mailbox to maintain the integrity of KISS frames.</dd> 
<dt><b>-h</b></dt> 
<dd>Enables hardware handshaking on the serial line to the TNC. The KISS specification states that no hardware flow control shall be used so the default is off. But some KISS implementations do use hardware flow control.</dd> 
<dt><b>-l</b></dt> 
<dd>Enables system logging, the default is off.</dd> 
<dt><b>-s speed</b></dt> 
<dd>Set the speed of the serial port.</dd> 
<dt><b>-p pollrate</b></dt> 
<dd>Enables polling. Polled mode is used by G8BPQ KISS roms to prevent contention on systems where multiple TNCs share the same serial line. Pollrate is interval between polls (in 100ms units).</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd> 
<dt><b>-x number</b></dt> 
<dd>This option is for Unix98 PTYs. It allocates &quot;number&quot; ptys; their names are written to stdout. When -x is used, the pty arguments are optional. &quot;mkiss -x 3 ttyname&quot; is an comfortable alternative to &quot;mkiss ttyname /dev/ptmx /dev/ptmx /dev/ptmx&quot;.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8), <b><a href="/docs/linux/man/8-ifconfig/">ifconfig</a></b>(8), <b><a href="/docs/linux/man/1-kill/">kill</a></b>(1).</p> <h2>AUTHORS</h2>
<p>Tomi Manninen OH2BNS &lt;oh2bns@sral.fi&gt; <br/> Jonathan Naylor G4KLX &lt;g4klx@g4klx.demon.co.uk&gt; <br/> Kevin Uhlir N0BEL &lt;kevinu@flochart.com&gt;</p>
