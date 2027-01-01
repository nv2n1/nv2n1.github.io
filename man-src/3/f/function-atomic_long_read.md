---
title: "function::atomic_long_read(3)"
name: "function-atomic_long_read"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-atomic_long_read/"
description: "function::atomic_long_read – Retrieves an atomic long variable from kernel memory"
---

<p>function::atomic_long_read – Retrieves an atomic long variable from kernel memory</p> <h2>SYNOPSIS</h2>
<pre><code>    atomic_long_read:long(addr:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>addr</i></p>
<p>pointer to atomic long variable</p> <h2>DESCRIPTION</h2>
<p>Safely perform the read of an atomic long variable. This will be a NOP on kernels that do not have ATOMIC_LONG_INIT set on the kernel config.</p> <h2>SEE ALSO0</h2>
<p><i>tapset::atomic</i>(3stap)</p>
