---
title: "probe::udp.recvmsg.return(3)"
name: "probe-udp-recvmsg-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-udp-recvmsg-return/"
description: "probe::udp.recvmsg.return – Fires whenever an attempt to receive a UDP message received is completed"
---

<p>probe::udp.recvmsg.return – Fires whenever an attempt to receive a UDP message received is completed</p> <h2>SYNOPSIS</h2>
<pre><code>udp.recvmsg.return </code></pre><h2>VALUES</h2>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>sport</i></p>
<p>UDP source port</p>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>dport</i></p>
<p>UDP destination port</p>
<p><i>name</i></p>
<p>The name of this probe</p>
<p><i>size</i></p>
<p>Number of bytes received by the process</p> <h2>CONTEXT</h2>
<p>The process which received a UDP message</p> <h2>SEE ALSO0</h2>
<p><i>tapset::udp</i>(3stap)</p>
