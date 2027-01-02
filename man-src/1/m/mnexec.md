---
title: "mnexec(1)"
name: "mnexec"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mnexec/"
description: "mnexec – execution utility for Mininet."
---

<p>mnexec – execution utility for Mininet.</p> <h2>SYNOPSIS</h2>
<pre><code>mnexec [-cdnp] [-a pid] [-g group] [-r rtprio] cmd args...</code></pre><h2>DESCRIPTION</h2>
<p>Execution utility for Mininet</p> <h2>OPTIONS</h2>
<p><b>-c</b>: close all file descriptors except stdin/out/error</p>
<p><b>-d</b>: detach from tty by calling setsid()</p>
<p><b>-n</b>: run in new network and mount namespaces</p>
<p><b>-p</b>: print ^A + pid</p>
<p><b>-a</b> pid: attach to pid's network and mount namespaces</p>
<p><b>-g</b> group: add to cgroup</p>
<p><b>-r</b> rtprio: run with SCHED_RR (usually requires <b>-g</b>)</p>
<p><b>-v</b>: print version</p>
