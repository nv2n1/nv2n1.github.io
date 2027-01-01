---
title: "probe::socket.read_iter.return(3)"
name: "probe-socket-read_iter-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-read_iter-return/"
description: "probe::socket.read_iter.return – Conclusion of message received via sock_read_iter"
---

<p>probe::socket.read_iter.return – Conclusion of message received via <b>sock_read_iter</b></p> <h2>SYNOPSIS</h2>
<pre><code>socket.read_iter.return </code></pre><h2>VALUES</h2>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>flags</i></p>
<p>Socket flags value</p>
<p><i>success</i></p>
<p>Was receive successful? (1 = yes, 0 = no)</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>size</i></p>
<p>Size of message received (in bytes) or error code if success = 0</p>
<p><i>type</i></p>
<p>Socket type value</p> <h2>CONTEXT</h2>
<p>The message receiver.</p> <h2>DESCRIPTION</h2>
<p>Fires at the conclusion of receiving a message on a socket via the <b>sock_read_iter</b> function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
