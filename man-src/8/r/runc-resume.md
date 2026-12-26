---
title: "runc-resume(8)"
name: "runc-resume"
section: "8"
letter: "r"
url: "/docs/linux/man/8-runc-resume/"
description: "runc-resume – resume all processes that have been previously paused"
---

<p><b>runc-resume</b> - resume all processes that have been previously paused</p>

 <h2>SYNOPSIS</h2>
<pre><code>runc resume container-id</code></pre><h2>DESCRIPTION</h2>
<p>The <b>resume</b> command resumes all processes in the instance of the container identified by <i>container-id</i>.</p>

<p>Use <b>runc list</b> to identify instances of containers and their current status.</p>

 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-runc-list/">runc-list</a></b>(8), <b><a href="/docs/linux/man/8-runc-pause/">runc-pause</a></b>(8), <b><a href="/docs/linux/man/8-runc/">runc</a></b>(8).</p>
