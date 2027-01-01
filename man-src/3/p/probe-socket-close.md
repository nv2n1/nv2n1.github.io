---
title: "probe::socket.close(3)"
name: "probe-socket-close"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-socket-close/"
description: "probe::socket.close – Close a socket"
---

<p>probe::socket.close – Close a socket</p> <h2>SYNOPSIS</h2>
<pre><code>socket.close </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>Name of this probe</p>
<p><i>type</i></p>
<p>Socket type value</p>
<p><i>family</i></p>
<p>Protocol family value</p>
<p><i>state</i></p>
<p>Socket state value</p>
<p><i>protocol</i></p>
<p>Protocol value</p>
<p><i>flags</i></p>
<p>Socket flags value</p> <h2>CONTEXT</h2>
<p>The requester (user process or kernel)</p> <h2>DESCRIPTION</h2>
<p>Fires at the beginning of closing a socket.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::socket</i>(3stap)</p>
