---
title: "tapset::memory(3)"
name: "tapset-memory"
section: "3"
letter: "t"
url: "/docs/linux/man/3-tapset-memory/"
description: "tapset::memory – systemtap memory tapset"
---

<p>tapset::memory – systemtap memory tapset</p>
 <h2>DESCRIPTION</h2><p> This family of probe points is used to probe memory-related events.</p>

<dl> 
<dt><b>vm_fault_contains</b></dt> 
<dd>Test return value for page fault reason</dd>
<dd>See <i>function::vm_fault_contains</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.pagefault</b></dt> 
<dd>Records that a page fault occurred</dd>
<dd>See <i>probe::vm.pagefault</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.pagefault.return</b></dt> 
<dd>Indicates what type of fault occurred</dd>
<dd>See <i>probe::vm.pagefault.return</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>addr_to_node</b></dt> 
<dd>Returns which node a given address belongs to within a NUMA system</dd>
<dd>See <i>function::addr_to_node</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.write_shared</b></dt> 
<dd>Attempts at writing to a shared page</dd>
<dd>See <i>probe::vm.write_shared</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.write_shared_copy</b></dt> 
<dd>Page copy for shared page write</dd>
<dd>See <i>probe::vm.write_shared_copy</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.mmap</b></dt> 
<dd>Fires when an mmap is requested</dd>
<dd>See <i>probe::vm.mmap</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.munmap</b></dt> 
<dd>Fires when an munmap is requested</dd>
<dd>See <i>probe::vm.munmap</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.brk</b></dt> 
<dd>Fires when a brk is requested (i.e. the heap will be resized)</dd>
<dd>See <i>probe::vm.brk</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.oom_kill</b></dt> 
<dd>Fires when a thread is selected for termination by the OOM killer</dd>
<dd>See <i>probe::vm.oom_kill</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.kmalloc</b></dt> 
<dd>Fires when kmalloc is requested</dd>
<dd>See <i>probe::vm.kmalloc</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.kmem_cache_alloc</b></dt> 
<dd>Fires when kmem_cache_alloc is requested</dd>
<dd>See <i>probe::vm.kmem_cache_alloc</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.kmalloc_node</b></dt> 
<dd>Fires when kmalloc_node is requested</dd>
<dd>See <i>probe::vm.kmalloc_node</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.kmem_cache_alloc_node</b></dt> 
<dd>Fires when kmem_cache_alloc_node is requested</dd>
<dd>See <i>probe::vm.kmem_cache_alloc_node</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.kfree</b></dt> 
<dd>Fires when kfree is requested</dd>
<dd>See <i>probe::vm.kfree</i>(3stap) <br/> for details.</dd></dl>
<dl> 
<dt><b>vm.kmem_cache_free</b></dt> 
<dd>Fires when kmem_cache_free is requested</dd>
<dd>See <i>probe::vm.kmem_cache_free</i>(3stap) <br/> for details.  </dd></dl> <h2>SEE ALSO</h2>
<p><i>function::vm_fault_contains</i>(3stap), <i>function::addr_to_node</i>(3stap), <i>probe::vm.pagefault</i>(3stap), <i>probe::vm.pagefault.return</i>(3stap), <i>probe::vm.write_shared</i>(3stap), <i>probe::vm.write_shared_copy</i>(3stap), <i>probe::vm.mmap</i>(3stap), <i>probe::vm.munmap</i>(3stap), <i>probe::vm.brk</i>(3stap), <i>probe::vm.oom_kill</i>(3stap), <i>probe::vm.kmalloc</i>(3stap), <i>probe::vm.kmem_cache_alloc</i>(3stap), <i>probe::vm.kmalloc_node</i>(3stap), <i>probe::vm.kmem_cache_alloc_node</i>(3stap), <i>probe::vm.kfree</i>(3stap), <i>probe::vm.kmem_cache_free</i>(3stap), <i><a href="/docs/linux/man/1-stap/">stap</a></i>(1), <i>stapprobes</i>(3stap)</p>
