---
title: "probe::tty.receive(3)"
name: "probe-tty-receive"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tty-receive/"
description: "probe::tty.receive – called when a tty receives a message"
---

<p>probe::tty.receive – called when a tty receives a message</p> <h2>SYNOPSIS</h2>
<pre><code>tty.receive </code></pre><h2>VALUES</h2>
<p><i>index</i></p>
<p>The tty Index</p>
<p><i>fp</i></p>
<p>The flag buffer</p>
<p><i>id</i></p>
<p>the tty id</p>
<p><i>count</i></p>
<p>The amount of characters received</p>
<p><i>driver_name</i></p>
<p>the driver name</p>
<p><i>name</i></p>
<p>the name of the module file</p>
<p><i>cp</i></p>
<p>the buffer that was received</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tty</i>(3stap)</p>
