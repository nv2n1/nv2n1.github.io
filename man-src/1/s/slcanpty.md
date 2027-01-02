---
title: "slcanpty(1)"
name: "slcanpty"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slcanpty/"
description: "slcanpty – manual page for slcanpty 2023.03-1build1"
---

<p>slcanpty – manual page for slcanpty 2023.03-1build1</p> <h2>SYNOPSIS</h2>
<pre><code>slcanpty &lt;pty&gt; &lt;can interface&gt;</code></pre><h2>DESCRIPTION</h2>
<p>slcanpty: adapter for applications using the slcan ASCII protocol.</p>
<p>slcanpty creates a pty for applications using the slcan ASCII protocol and converts the ASCII data to a CAN network interface (and vice versa)</p> <h2>EXAMPLES</h2>
<p>slcanpty /dev/ptyc0 can0 - creates /dev/ttyc0 for the slcan application</p>
<p>e.g. for pseudo-terminal 'slcanpty /dev/ptmx can0' creates /dev/pts/N</p>
