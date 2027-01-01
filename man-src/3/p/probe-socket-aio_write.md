---
title: "probe::socket.aio_write(3)"
name: "probe-socket-aio_write"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-aio_write/"
description: "probe::socket.aio_write – Message send via sock_aio_write"
---

<p>probe::socket.aio_write – Message send via <b>sock_aio_write</b></p> <h2>SYNOPSIS</h2>
<pre><code>socket.aio_write </code></pre><h2>VALUES</h2>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>flags</i></p>
<p>Socket flags value</p>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>size</i></p>
<p>Message size in bytes</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>name</i></p>
<p>Name of this probe</p> <h2>CONTEXT</h2>
<p>The message sender</p> <h2>DESCRIPTION</h2>
<p>Fires at the beginning of sending a message on a socket via the <b>sock_aio_write</b> function</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
