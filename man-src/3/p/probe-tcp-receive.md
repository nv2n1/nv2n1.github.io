---
title: "probe::tcp.receive(3)"
name: "probe-tcp-receive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcp-receive/"
description: "probe::tcp.receive – Called when a TCP packet is received"
---

<p>probe::tcp.receive – Called when a TCP packet is received</p> <h2>SYNOPSIS</h2>
<pre><code>tcp.receive </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>iphdr</i></p>
<p>IP header address</p>
<p><i>dport</i></p>
<p>TCP destination port</p>
<p><i>sport</i></p>
<p>TCP source port</p>
<p><i>fin</i></p>
<p>TCP FIN flag</p>
<p><i>protocol</i></p>
<p>Packet protocol from driver</p>
<p><i>syn</i></p>
<p>TCP SYN flag</p>
<p><i>psh</i></p>
<p>TCP PSH flag</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>ack</i></p>
<p>TCP ACK flag</p>
<p><i>rst</i></p>
<p>TCP RST flag</p>
<p><i>urg</i></p>
<p>TCP URG flag</p>
<p><i>name</i></p>
<p>Name of the probe point</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcp</i>(3stap)</p>
