---
title: "probe::socket.send(3)"
name: "probe-socket-send"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-send/"
description: "probe::socket.send – Message sent on a socket."
---

<p>probe::socket.send – Message sent on a socket.</p> <h2>SYNOPSIS</h2>
<pre><code>socket.send </code></pre><h2>VALUES</h2>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>size</i></p>
<p>Size of message sent (in bytes) or error code if success = 0</p>
<p><i>success</i></p>
<p>Was send successful? (1 = yes, 0 = no)</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>flags</i></p>
<p>Socket flags value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>family</i></p>
<p>Protocol family value</p> <h2>CONTEXT</h2>
<p>The message sender</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
