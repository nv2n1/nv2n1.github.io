---
title: "probe::udp.recvmsg(3)"
name: "probe-udp-recvmsg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-udp-recvmsg/"
description: "probe::udp.recvmsg – Fires whenever a UDP message is received"
---

<p>probe::udp.recvmsg – Fires whenever a UDP message is received</p> <h2>SYNOPSIS</h2>
<pre><code>udp.recvmsg </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>sport</i></p>
<p>UDP source port</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>dport</i></p>
<p>UDP destination port</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>name</i></p>
<p>The name of this probe</p>
<p><i>sock</i></p>
<p>Network socket used by the process</p>
<p><i>size</i></p>
<p>Number of bytes received by the process</p> <h2>CONTEXT</h2>
<p>The process which received a UDP message</p> <h2>SEE ALSO0</h2>
<p><i>tapset::udp</i>(3stap)</p>
