---
title: "icerun(1)"
name: "icerun"
section: "1"
letter: "i"
url: "/docs/linux/man/1-icerun/"
description: "icerun – Icecream custom command wrapper"
---

<p>icerun – Icecream custom command wrapper</p> <h2>SYNOPSIS</h2>
<pre><code>icerun
[command] [command options]</code></pre><h2>DESCRIPTION</h2>
<p>icerun is the Icecream custom command wrapper. It simply executes the passed command, but limits the number of parallel invocations the same way local compilations are limited. Since builds using Icecream usually require increasing the parallelism of a build, wrapping custom resource-demanding commands this way prevents these commnads from overloading the system.</p> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/7-icecream/">icecream</a>(7), icecc(1), <a href="/docs/linux/man/1-icecc-scheduler/">icecc-scheduler</a>(1), <a href="/docs/linux/man/1-iceccd/">iceccd</a>(1), icemon(1)</p> <h2>AUTHOR</h2>
<p>Cornelius Schumacher</p>
