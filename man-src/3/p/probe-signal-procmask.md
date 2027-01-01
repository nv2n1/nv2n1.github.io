---
title: "probe::signal.procmask(3)"
name: "probe-signal-procmask"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-procmask/"
description: "probe::signal.procmask – Examining or changing blocked signals"
---

<p>probe::signal.procmask – Examining or changing blocked signals</p> <h2>SYNOPSIS</h2>
<pre><code>signal.procmask </code></pre><h2>VALUES</h2>
<p><i>oldsigset_addr</i></p>
<p>The old address of the signal set (sigset_t)</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>how</i></p>
<p>Indicates how to change the blocked signals; possible values are SIG_BLOCK=0 (for blocking signals), SIG_UNBLOCK=1 (for unblocking signals), and SIG_SETMASK=2 for setting the signal mask.</p>
<p><i>sigset</i></p>
<p>The actual value to be set for sigset_t (correct?)</p>
<p><i>sigset_addr</i></p>
<p>The address of the signal set (sigset_t) to be implemented</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
