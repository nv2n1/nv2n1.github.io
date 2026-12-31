---
title: "ax25mond(8)"
name: "ax25mond"
section: "8"
letter: "a"
url: "/docs/linux/man/8-ax25mond/"
description: "ax25mond – dump the AX.25 network traffic and and provide sockets where the received data will be retransmitted"
---

<p>ax25mond – dump the AX.25 network traffic and and provide sockets where the received data will be retransmitted</p> <h2>SYNOPSIS</h2>
<pre><code>ax25mond [-v|--version]</code></pre><h2>DESCRIPTION</h2>
<p><b>Ax25mond</b> will first read its configuration file /etc/ax25/ax25mond.conf. It will then wait for connects on the sockets specified in this file. When connected, it will transmit all data which it has received on the AX.25 monitor socket.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-v, --version</b></dt> 
<dd>Displays the version number and some copyright information.</dd>
</dl> <h2>AUTHOR</h2>
<p>Johann Hanne, DH3MB &lt;jonny@baycom.org&gt;</p>
