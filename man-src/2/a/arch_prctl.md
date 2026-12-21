---

title: "arch_prctl(2)"
name: "arch_prctl"
section: "2"
letter: "a"
url: "/docs/linux/man/2-arch_prctl/"
description: "arch_prctl – set architecture-specific thread state"
---

<p>arch_prctl – set architecture-specific thread state</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/prctl.h&gt;        /* Definition of ARCH_* constants */
#include &lt;sys/syscall.h&gt;      /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(SYS_arch_prctl, int op, unsigned long addr);
int syscall(SYS_arch_prctl, int op, unsigned long *addr);</code></pre><p>Note: glibc provides no wrapper for arch_prctl(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>arch_prctl</b>() sets architecture-specific process or thread state. <i>op</i> selects an operation and passes argument <i>addr</i> to it; <i>addr</i> is interpreted as either an <i>unsigned long</i> for the &quot;set&quot; operations, or as an <i>unsigned long *</i>, for the &quot;get&quot; operations.</p>
<p>Subfunctions for both x86 and x86-64 are:</p>
<dl> 
<dt><b>ARCH_SET_CPUID</b> (since Linux 4.12)</dt> 
<dd>Enable (<i>addr != 0</i>) or disable (<i>addr == 0</i>) the <i>cpuid</i> instruction for the calling thread. The instruction is enabled by default. If disabled, any execution of a <i>cpuid</i> instruction will instead generate a <b>SIGSEGV</b> signal. This feature can be used to emulate <i>cpuid</i> results that differ from what the underlying hardware would have produced (e.g., in a paravirtualization setting).</dd>
<dd>The <b>ARCH_SET_CPUID</b> setting is preserved across <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) and <b><a href="/docs/linux/man/2-clone/">clone</a></b>(2) but reset to the default (i.e., <i>cpuid</i> enabled) on <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2).</dd></dl>
<dl> 
<dt><b>ARCH_GET_CPUID</b> (since Linux 4.12)</dt> 
<dd>Return the setting of the flag manipulated by <b>ARCH_SET_CPUID</b> as the result of the system call (1 for enabled, 0 for disabled). <i>addr</i> is ignored.</dd> 
<dt>Subfunctions for x86-64 only are:</dt> 
 
<dt><b>ARCH_SET_FS</b></dt> 
<dd>Set the 64-bit base for the <i>FS</i> register to <i>addr</i>.</dd> 
<dt><b>ARCH_GET_FS</b></dt> 
<dd>Return the 64-bit base value for the <i>FS</i> register of the calling thread in the <i>unsigned long</i> pointed to by <i>addr</i>.</dd> 
<dt><b>ARCH_SET_GS</b></dt> 
<dd>Set the 64-bit base for the <i>GS</i> register to <i>addr</i>.</dd> 
<dt><b>ARCH_GET_GS</b></dt> 
<dd>Return the 64-bit base value for the <i>GS</i> register of the calling thread in the <i>unsigned long</i> pointed to by <i>addr</i>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>arch_prctl</b>() returns 0; on error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>addr</i> points to an unmapped address or is outside the process address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>op</i> is not a valid operation.</dd> 
<dt><b>ENODEV</b></dt> 
<dd><b>ARCH_SET_CPUID</b> was requested, but the underlying hardware does not support CPUID faulting.</dd> 
<dt><b>EPERM</b></dt> 
<dd><i>addr</i> is outside the process address space.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux/x86-64.</p> <h2>NOTES</h2>
<p><b>arch_prctl</b>() is supported only on Linux/x86-64 for 64-bit programs currently.</p>
<p>The 64-bit base changes when a new 32-bit segment selector is loaded.</p>
<p><b>ARCH_SET_GS</b> is disabled in some kernels.</p>
<p>Context switches for 64-bit segment bases are rather expensive. As an optimization, if a 32-bit TLS base address is used, <b>arch_prctl</b>() may use a real TLS entry as if <b><a href="/docs/linux/man/2-set_thread_area/">set_thread_area</a></b>(2) had been called, instead of manipulating the segment base register directly. Memory in the first 2 GB of address space can be allocated by using <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) with the <b>MAP_32BIT</b> flag.</p>
<p>Because of the aforementioned optimization, using <b>arch_prctl</b>() and <b><a href="/docs/linux/man/2-set_thread_area/">set_thread_area</a></b>(2) in the same thread is dangerous, as they may overwrite each other's TLS entries.</p>
<p><i>FS</i> may be already used by the threading library. Programs that use <b>ARCH_SET_FS</b> directly are very likely to crash.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2), <b><a href="/docs/linux/man/2-modify_ldt/">modify_ldt</a></b>(2), <b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2), <b><a href="/docs/linux/man/2-set_thread_area/">set_thread_area</a></b>(2)</p>
<p>AMD X86-64 Programmer's manual</p>
