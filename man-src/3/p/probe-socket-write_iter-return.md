---
title: "probe::socket.write_iter.return(3)"
name: "probe-socket-write_iter-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-write_iter-return/"
description: "probe::socket.write_iter.return – Conclusion of message send via sock_write_iter"
---

<p>probe::socket.write_iter.return – Conclusion of message send via <b>sock_write_iter</b></p> <h2>SYNOPSIS</h2>
<pre><code>socket.write_iter.return </code></pre><h2>VALUES</h2>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>flags</i></p>
<p>Socket flags value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>success</i></p>
<p>Was receive successful? (1 = yes, 0 = no)</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>size</i></p>
<p>Size of message received (in bytes) or error code if success = 0</p> <h2>CONTEXT</h2>
<p>The message receiver.</p> <h2>DESCRIPTION</h2>
<p>Fires at the conclusion of sending a message on a socket via the <b>sock_write_iter</b> function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
