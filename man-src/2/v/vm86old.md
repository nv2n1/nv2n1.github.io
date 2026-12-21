---

title: "vm86old(2)"
name: "vm86old"
section: "2"
letter: "v"
url: "/docs/linux/man/2-vm86old/"
description: "vm86old, vm86 – enter virtual 8086 mode"
---

<p>vm86old, vm86 – enter virtual 8086 mode</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/vm86.h&gt;
int vm86old(struct vm86_struct *info);
int vm86(unsigned long fn, struct vm86plus_struct *v86);</code></pre><h2>DESCRIPTION</h2>
<p>The system call <b>vm86</b>() was introduced in Linux 0.97p2. In Linux 2.1.15 and 2.0.28, it was renamed to <b>vm86old</b>(), and a new <b>vm86</b>() was introduced. The definition of <i>struct vm86_struct</i> was changed in 1.1.8 and 1.1.9.</p>
<p>These calls cause the process to enter VM86 mode (virtual-8086 in Intel literature), and are used by <b>dosemu</b>.</p>
<p>VM86 mode is an emulation of real mode within a protected mode task.</p> <h2>RETURN VALUE</h2>
<p>On success, zero is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>This return value is specific to i386 and indicates a problem with getting user-space data.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>This return value indicates the call is not implemented on the present architecture.</dd> 
<dt><b>EPERM</b></dt> 
<dd>Saved kernel stack exists. (This is a kernel sanity check; the saved stack should exist only within vm86 mode itself.)</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux on 32-bit Intel processors.</p>
