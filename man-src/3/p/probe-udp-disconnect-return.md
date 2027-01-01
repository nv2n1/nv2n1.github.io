---
title: "probe::udp.disconnect.return(3)"
name: "probe-udp-disconnect-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-udp-disconnect-return/"
description: "probe::udp.disconnect.return – UDP has been disconnected successfully"
---

<p>probe::udp.disconnect.return – UDP has been disconnected successfully</p> <h2>SYNOPSIS</h2>
<pre><code>udp.disconnect.return </code></pre><h2>VALUES</h2>
<p><i>dport</i></p>
<p>UDP destination port</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>name</i></p>
<p>The name of this probe</p>
<p><i>sport</i></p>
<p>UDP source port</p>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>ret</i></p>
<p>Error code (0: no error)</p> <h2>CONTEXT</h2>
<p>The process which requested a UDP disconnection</p> <h2>SEE ALSO0</h2>
<p><i>tapset::udp</i>(3stap)</p>
