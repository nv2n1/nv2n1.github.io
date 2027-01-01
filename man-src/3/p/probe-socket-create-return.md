---
title: "probe::socket.create.return(3)"
name: "probe-socket-create-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-create-return/"
description: "probe::socket.create.return – Return from Creation of a socket"
---

<p>probe::socket.create.return – Return from Creation of a socket</p> <h2>SYNOPSIS</h2>
<pre><code>socket.create.return </code></pre><h2>VALUES</h2>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>requester</i></p>
<p>Requested by user process or the kernel (1 = kernel, 0 = user)</p>
<p><i>success</i></p>
<p>Was socket creation successful? (1 = yes, 0 = no)</p>
<p><i>err</i></p>
<p>Error code if success == 0</p>
<p><i>name</i></p>
<p>Name of this probe</p> <h2>CONTEXT</h2>
<p>The requester (user process or kernel)</p> <h2>DESCRIPTION</h2>
<p>Fires at the conclusion of creating a socket.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
