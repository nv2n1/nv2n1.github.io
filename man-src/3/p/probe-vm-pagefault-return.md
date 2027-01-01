---
title: "probe::vm.pagefault.return(3)"
name: "probe-vm-pagefault-return"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-pagefault-return/"
description: "probe::vm.pagefault.return – Indicates what type of fault occurred"
---

<p>probe::vm.pagefault.return – Indicates what type of fault occurred</p> <h2>SYNOPSIS</h2>
<pre><code>vm.pagefault.return </code></pre><h2>VALUES</h2>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>fault_type</i></p>
<p>returns either 0 (VM_FAULT_OOM) for out of memory faults, 2 (VM_FAULT_MINOR) for minor faults, 3 (VM_FAULT_MAJOR) for major faults, or 1 (VM_FAULT_SIGBUS) if the fault was neither OOM, minor fault, nor major fault.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
