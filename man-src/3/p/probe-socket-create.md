---
title: "probe::socket.create(3)"
name: "probe-socket-create"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-create/"
description: "probe::socket.create – Creation of a socket"
---

<p>probe::socket.create – Creation of a socket</p> <h2>SYNOPSIS</h2>
<pre><code>socket.create </code></pre><h2>VALUES</h2>
<p><i>requester</i></p>
<p>Requested by user process or the kernel (1 = kernel, 0 = user)</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>family</i></p>
<p>Protocol family value</p> <h2>CONTEXT</h2>
<p>The requester (see requester variable)</p> <h2>DESCRIPTION</h2>
<p>Fires at the beginning of creating a socket.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
