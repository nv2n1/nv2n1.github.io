---
title: "probe::signal.pending(3)"
name: "probe-signal-pending"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-pending/"
description: "probe::signal.pending – Examining pending signal"
---

<p>probe::signal.pending – Examining pending signal</p> <h2>SYNOPSIS</h2>
<pre><code>signal.pending </code></pre><h2>VALUES</h2>
<p><i>sigset_add</i></p>
<p>The address of the user-space signal set (sigset_t)</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>sigset_size</i></p>
<p>The size of the user-space signal set</p> <h2>DESCRIPTION</h2>
<p>This probe is used to examine a set of signals pending for delivery to a specific thread. This normally occurs when the do_sigpending kernel function is executed.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
