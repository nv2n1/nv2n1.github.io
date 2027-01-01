---
title: "minherit(2)"
name: "minherit"
section: "2"
letter: "m"
url: "/docs/linux/man/2-minherit/"
description: "minherit – control the inheritance of pages"
---

<p><code>minherit</code> – control the inheritance of pages</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/mman.h&gt;
int
minherit(void *addr, size_t len, int inherit);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>minherit</code>() system call changes the specified pages to have the inheritance characteristic <var>inherit</var>. Not all implementations will guarantee that the inheritance characteristic can be set on a page basis; the granularity of changes may be as large as an entire region. FreeBSD is capable of adjusting inheritance characteristics on a page basis. Inheritance only effects children created by <code>fork</code>(). It has no effect on <code>exec</code>(). exec'd processes replace their address space entirely. This system call also has no effect on the parent's address space (other than to potentially share the address space with its children).</p>
<p>Inheritance is a rather esoteric feature largely superseded by the <code>MAP_SHARED</code> feature of <code>mmap</code>(). However, it is possible to use <code>minherit</code>() to share a block of memory between parent and child that has been mapped <code>MAP_PRIVATE</code>. That is, modifications made by parent or child are shared but the original underlying file is left untouched.</p>
<dl> 
<dt><code>INHERIT_SHARE</code></dt> 
<dd>This option causes the address space in question to be shared between parent and child. It has no effect on how the original underlying backing store was mapped.</dd> 
<dt><code>INHERIT_NONE</code></dt> 
<dd>This option prevents the address space in question from being inherited at all. The address space will be unmapped in the child.</dd> 
<dt><code>INHERIT_COPY</code></dt> 
<dd>This option causes the child to inherit the address space as copy-on-write. This option also has an unfortunate side effect of causing the parent address space to become copy-on-write when the parent forks. If the original mapping was <code>MAP_SHARED</code>, it will no longer be shared in the parent after the parent forks and there is no way to get the previous shared-backing-store mapping without unmapping and remapping the address space in the parent.</dd> 
<dt><code>INHERIT_ZERO</code></dt> 
<dd>This option causes the address space in question to be mapped as new anonymous pages, which would be initialized to all zero bytes, in the child process.</dd>
</dl> <h2>RETURN VALUES</h2>
<p>The <code>minherit</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>ERRORS</h2>
<p>The <code>minherit</code>() system call will fail if:</p>
<dl> 
<dt>[<code>EINVAL</code>]</dt> 
<dd>The virtual address range specified by the <var>addr</var> and <var>len</var> arguments is not valid.</dd> 
<dt>[<code>EACCES</code>]</dt> 
<dd>The flags specified by the <var>inherit</var> argument were not valid for the pages specified by the <var>addr</var> and <var>len</var> arguments.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-fork/">fork</a>(2), <a href="/docs/linux/man/2-madvise/">madvise</a>(2), <a href="/docs/linux/man/2-mincore/">mincore</a>(2), <a href="/docs/linux/man/2-mprotect/">mprotect</a>(2), <a href="/docs/linux/man/2-msync/">msync</a>(2), <a href="/docs/linux/man/2-munmap/">munmap</a>(2), rfork(2)</p> <h2>HISTORY</h2>
<p>The <code>minherit</code>() system call first appeared in OpenBSD and then in FreeBSD 2.2.</p>
<p>The <code>INHERIT_ZERO</code> support first appeared in OpenBSD 5.6 and then in FreeBSD 12.0.</p> <h2>BUGS</h2>
<p>Once you set inheritance to <code>MAP_PRIVATE</code> or <code>MAP_SHARED</code>, there is no way to recover the original copy-on-write semantics short of unmapping and remapping the area.</p>
