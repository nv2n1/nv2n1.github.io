---
title: "probe::vm.pagefault(3)"
name: "probe-vm-pagefault"
section: "3"
letter: "p"
url: "/docs/linux/man/3-probe-vm-pagefault/"
description: "probe::vm.pagefault – Records that a page fault occurred"
---

<p>probe::vm.pagefault – Records that a page fault occurred</p> <h2>SYNOPSIS</h2>
<pre><code>vm.pagefault </code></pre><h2>VALUES</h2>
<p><i>write_access</i></p>
<p>indicates whether this was a write or read access; 1 indicates a write, while 0 indicates a read</p>
<p><i>name</i></p>
<p>name of the probe point</p>
<p><i>address</i></p>
<p>the address of the faulting memory access; i.e. the address that caused the page fault</p> <h2>CONTEXT</h2>
<p>The process which triggered the fault</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
