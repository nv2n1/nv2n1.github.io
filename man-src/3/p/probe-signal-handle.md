---
title: "probe::signal.handle(3)"
name: "probe-signal-handle"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-signal-handle/"
description: "probe::signal.handle – Signal handler being invoked"
---

<p>probe::signal.handle – Signal handler being invoked</p> <h2>SYNOPSIS</h2>
<pre><code>signal.handle </code></pre><h2>VALUES</h2>
<p><i>sig_name</i></p>
<p>A string representation of the signal</p>
<p><i>sig</i></p>
<p>The signal number that invoked the signal handler</p>
<p><i>sig_mode</i></p>
<p>Indicates whether the signal was a user-mode or kernel-mode signal</p>
<p><i>sinfo</i></p>
<p>The address of the siginfo table</p>
<p><i>name</i></p>
<p>Name of the probe point</p>
<p><i>ka_addr</i></p>
<p>The address of the k_sigaction table associated with the signal</p>
<p><i>sig_code</i></p>
<p>The si_code value of the siginfo signal</p>
<p><i>oldset_addr</i></p>
<p>The address of the bitmask array of blocked signals (deprecated in SystemTap 2.1)</p>
<p><i>regs</i></p>
<p>The address of the kernel-mode stack area (deprecated in SystemTap 2.1)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::signal</i>(3stap)</p>
