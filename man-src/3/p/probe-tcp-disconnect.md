---
title: "probe::tcp.disconnect(3)"
name: "probe-tcp-disconnect"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcp-disconnect/"
description: "probe::tcp.disconnect – TCP socket disconnection"
---

<p>probe::tcp.disconnect – TCP socket disconnection</p> <h2>SYNOPSIS</h2>
<pre><code>tcp.disconnect </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>IP address family</p>
<p><i>dport</i></p>
<p>TCP destination port</p>
<p><i>sport</i></p>
<p>TCP source port</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>flags</i></p>
<p>TCP flags (e.g. FIN, etc)</p>
<p><i>sock</i></p>
<p>Network socket</p>
<p><i>saddr</i></p>
<p>A string representing the source IP address</p>
<p><i>daddr</i></p>
<p>A string representing the destination IP address</p> <h2>CONTEXT</h2>
<p>The process which disconnects tcp</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcp</i>(3stap)</p>
