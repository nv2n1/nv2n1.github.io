---
title: "probe::socket.writev.return(3)"
name: "probe-socket-writev-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-writev-return/"
description: "probe::socket.writev.return – Conclusion of message sent via socket_writev"
---

<p>probe::socket.writev.return – Conclusion of message sent via <b>socket_writev</b></p> <h2>SYNOPSIS</h2>
<pre><code>socket.writev.return </code></pre><h2>VALUES</h2>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>flags</i></p>
<p>Socket flags value</p>
<p><i>success</i></p>
<p>Was send successful? (1 = yes, 0 = no)</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>size</i></p>
<p>Size of message sent (in bytes) or error code if success = 0</p> <h2>CONTEXT</h2>
<p>The message receiver.</p> <h2>DESCRIPTION</h2>
<p>Fires at the conclusion of sending a message on a socket via the <b>sock_writev</b> function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
