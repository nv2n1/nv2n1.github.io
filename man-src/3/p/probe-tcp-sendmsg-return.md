---
title: "probe::tcp.sendmsg.return(3)"
name: "probe-tcp-sendmsg-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-tcp-sendmsg-return/"
description: "probe::tcp.sendmsg.return – Sending TCP message is done"
---

<p>probe::tcp.sendmsg.return – Sending TCP message is done</p> <h2>SYNOPSIS</h2>
<pre><code>tcp.sendmsg.return </code></pre><h2>VALUES</h2>
<p><i>size</i></p>
<p>Number of bytes sent or error code if an error occurred.</p>
<p><i>name</i></p>
<p>Name of this probe</p> <h2>CONTEXT</h2>
<p>The process which sends a tcp message</p> <h2>SEE ALSO0</h2>
<p><i>tapset::tcp</i>(3stap)</p>
