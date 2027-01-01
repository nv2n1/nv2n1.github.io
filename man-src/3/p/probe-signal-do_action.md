---
title: "probe::signal.do_action(3)"
name: "probe-signal-do_action"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-do_action/"
description: "probe::signal.do_action – Examining or changing a signal action"
---

<p>probe::signal.do_action – Examining or changing a signal action</p> <h2>SYNOPSIS</h2>
<pre><code>signal.do_action </code></pre><h2>VALUES</h2>
<p><i>sigact_addr</i></p>
<p>The address of the new sigaction struct associated with the signal</p>
<p><i>oldsigact_addr</i></p>
<p>The address of the old sigaction struct associated with the signal</p>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>sig</i></p>
<p>The signal to be examined/changed</p>
<p><i>sa_mask</i></p>
<p>The new mask of the signal</p>
<p><i>sa_handler</i></p>
<p>The new handler of the signal</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
