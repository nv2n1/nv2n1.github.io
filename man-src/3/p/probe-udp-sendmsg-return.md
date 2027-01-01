---
title: "probe::udp.sendmsg.return(3)"
name: "probe-udp-sendmsg-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-udp-sendmsg-return/"
description: "probe::udp.sendmsg.return – Fires whenever an attempt to send a UDP message is completed"
---

<p>probe::udp.sendmsg.return – Fires whenever an attempt to send a UDP message is completed</p> <h2>SYNOPSIS</h2>
<pre><code>udp.sendmsg.return </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>The name of this probe</p>
<p><i>size</i></p>
<p>Number of bytes sent by the process</p> <h2>CONTEXT</h2>
<p>The process which sent a UDP message</p> <h2>SEE ALSO0</h2>
<p><i>tapset::udp</i>(3stap)</p>
