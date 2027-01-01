---
title: "probe::tcp.recvmsg(3)"
name: "probe-tcp-recvmsg"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcp-recvmsg/"
description: "probe::tcp.recvmsg – Receiving TCP message"
---

<p>probe::tcp.recvmsg – Receiving TCP message</p> <h2>SYNOPSIS</h2>
<pre><code>tcp.recvmsg </code></pre><h2>VALUES</h2>
<p><i>size</i></p>
<p>Number of bytes to be received</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>sock</i></p>
<p>Network socket</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>dport</i></p>
<p>TCP destination port</p>
<p><i>sport</i></p>
<p>TCP source port</p> <h2>CONTEXT</h2>
<p>The process which receives a tcp message</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcp</i>(3stap)</p>
