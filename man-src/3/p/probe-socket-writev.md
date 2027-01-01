---
title: "probe::socket.writev(3)"
name: "probe-socket-writev"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-writev/"
description: "probe::socket.writev – Message sent via socket_writev"
---

<p>probe::socket.writev – Message sent via <b>socket_writev</b></p> <h2>SYNOPSIS</h2>
<pre><code>socket.writev </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>size</i></p>
<p>Message size in bytes</p>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>flags</i></p>
<p>Socket flags value</p> <h2>CONTEXT</h2>
<p>The message sender</p> <h2>DESCRIPTION</h2>
<p>Fires at the beginning of sending a message on a socket via the <b>sock_writev</b> function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
