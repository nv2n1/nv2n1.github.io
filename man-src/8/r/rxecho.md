---
title: "rxecho(8)"
name: "rxecho"
section: "8"
letter: "r"
url: "/docs/linux/man/8-rxecho/"
description: "rxecho – Route AX.25 packets between ports transparently."
---

<p>rxecho – Route AX.25 packets between ports transparently.</p> <h2>SYNOPSIS</h2>
<pre><code>rxecho [-l] [-v]</code></pre><h2>DESCRIPTION</h2>
<p><b>Rxecho</b> copies AX.25 frames between interfaces without altering their contents. The purpose of this utility is to allow other AX.25 aware programs/computers to share the same AX.25 ports as the Linux kernel AX.25 code. It could be used to route packets out onto another serial port to allow another machine running DOS based programs to share the same radio ports as the Linux machine, or it could route packets out onto a pseudo-tty to another application on the same machine. The copying could even be to another radio port.</p>
<p>The copying of the packets is controlled by a configuration file rxecho.conf(5), which can be set up to selectively copy packets.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-l</b></dt> 
<dd>Enables logging of errors to the system log, the default is off.</dd> 
<dt><b>-v</b></dt> 
<dd>Display the version.</dd>
</dl> <h2>FILES</h2>
<pre>/etc/ax25/axports
/etc/ax25/rxecho.conf</pre> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/5-axports/">axports</a></b>(5), <b>rxecho.conf</b>(5), <b><a href="/docs/linux/man/8-kissattach/">kissattach</a></b>(8).</p> <h2>AUTHOR</h2>
<p>Tomi Manninen OH2BNS &lt;oh2bns@sral.fi&gt;</p>
