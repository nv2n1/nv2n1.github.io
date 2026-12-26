---
title: "runc-pause(8)"
name: "runc-pause"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-pause/"
description: "runc-pause – suspend all processes inside the container"
---

<p><b>runc-pause</b> - suspend all processes inside the container</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc pause container-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>pause</b> command suspends all processes in the instance of the container identified by <i>container-id</i>.</p>

<p>Use <b>runc list</b> to identify instances of containers and their current status.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-list/">runc-list</a></b>(8), <b><a href="/docs/linux/man/8-runc-resume/">runc-resume</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
