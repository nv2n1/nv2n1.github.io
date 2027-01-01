---
title: "function::vm_fault_contains(3)"
name: "function-vm_fault_contains"
section: "3"
letter: "f"
url: "/docs/linux/man/3-function-vm_fault_contains/"
description: "function::vm_fault_contains – Test return value for page fault reason"
---

<p>function::vm_fault_contains – Test return value for page fault reason</p> <h2>SYNOPSIS</h2>
<pre><code>    vm_fault_contains:long(value:long,test:long)</code></pre><h2>ARGUMENTS</h2>
<p><i>value</i></p>
<p>the fault_type returned by vm.page_fault.return</p>
<p><i>test</i></p>
<p>the type of fault to test for (VM_FAULT_OOM or similar)</p> <h2>SEE ALSO0</h2>
<p><i>tapset::memory</i>(3stap)</p>
