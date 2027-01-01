---
title: "probe::socket.receive(3)"
name: "probe-socket-receive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-receive/"
description: "probe::socket.receive – Message received on a socket."
---

<p>probe::socket.receive – Message received on a socket.</p> <h2>SYNOPSIS</h2>
<pre><code>socket.receive </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>flags</i></p>
<p>Socket flags value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>success</i></p>
<p>Was send successful? (1 = yes, 0 = no)</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>size</i></p>
<p>Size of message received (in bytes) or error code if success = 0</p> <h2>CONTEXT</h2>
<p>The message receiver</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
