---
title: "probe::udp.disconnect(3)"
name: "probe-udp-disconnect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-udp-disconnect/"
description: "probe::udp.disconnect – Fires when a process requests for a UDP disconnection"
---

<p>probe::udp.disconnect – Fires when a process requests for a UDP disconnection</p> <h2>SYNOPSIS</h2>
<pre><code>udp.disconnect </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>sport</i></p>
<p>UDP source port</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p>
<p><i>name</i></p>
<p>The name of this probe</p>
<p><i>dport</i></p>
<p>UDP destination port</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>flags</i></p>
<p>Flags (e.g. FIN, etc)</p>
<p><i>sock</i></p>
<p>Network socket used by the process</p> <h2>CONTEXT</h2>
<p>The process which requests a UDP disconnection</p> <h2>SEE ALSO0</h2>
<p><i>tapset::udp</i>(3stap)</p>
