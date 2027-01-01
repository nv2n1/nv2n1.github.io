---
title: "probe::udp.sendmsg(3)"
name: "probe-udp-sendmsg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-udp-sendmsg/"
description: "probe::udp.sendmsg – Fires whenever a process sends a UDP message"
---

<p>probe::udp.sendmsg – Fires whenever a process sends a UDP message</p> <h2>SYNOPSIS</h2>
<pre><code>udp.sendmsg </code></pre><h2>VALUES</h2>
<p><i>size</i></p>
<p>Number of bytes sent by the process</p>
<p><i>sock</i></p>
<p>Network socket used by the process</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>dport</i></p>
<p>UDP destination port</p>
<p><i>name</i></p>
<p>The name of this probe</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>sport</i></p>
<p>UDP source port</p>
<p><i>family</i></p>
<p>IP address family</p> <h2>CONTEXT</h2>
<p>The process which sent a UDP message</p> <h2>SEE ALSO0</h2>
<p><i>tapset::udp</i>(3stap)</p>
