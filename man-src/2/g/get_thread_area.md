---

title: "get_thread_area(2)"
name: "get_thread_area"
section: "2"
letter: "g"
url: "/docs/linux/man/2-get_thread_area/"
description: "get_thread_area, set_thread_area – manipulate thread-local storage information"
---

<p>get_thread_area, set_thread_area – manipulate thread-local storage information</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/syscall.h&gt;     /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
#if defined __i386__ || defined __x86_64__
# include &lt;asm/ldt.h&gt;        /* Definition of struct user_desc */
int syscall(SYS_get_thread_area, struct user_desc *u_info);
int syscall(SYS_set_thread_area, struct user_desc *u_info);
#elif defined __m68k__
int syscall(SYS_get_thread_area);
int syscall(SYS_set_thread_area, unsigned long tp);
#elif defined __mips__ || defined __csky__
int syscall(SYS_set_thread_area, unsigned long addr);
#endif</code></pre><p>Note: glibc provides no wrappers for these system calls, necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p>These calls provide architecture-specific support for a thread-local storage implementation. At the moment, <b>set_thread_area</b>() is available on m68k, MIPS, C-SKY, and x86 (both 32-bit and 64-bit variants); <b>get_thread_area</b>() is available on m68k and x86.</p>
<p>On m68k, MIPS and C-SKY, <b>set_thread_area</b>() allows storing an arbitrary pointer (provided in the <b>tp</b> argument on m68k and in the <b>addr</b> argument on MIPS and C-SKY) in the kernel data structure associated with the calling thread; this pointer can later be retrieved using <b>get_thread_area</b>() (see also NOTES for information regarding obtaining the thread pointer on MIPS).</p>
<p>On x86, Linux dedicates three global descriptor table (GDT) entries for thread-local storage. For more information about the GDT, see the Intel Software Developer's Manual or the AMD Architecture Programming Manual.</p>
<p>Both of these system calls take an argument that is a pointer to a structure of the following type:</p>

<pre>struct user_desc {
    unsigned int  entry_number;
    unsigned int  base_addr;
    unsigned int  limit;
    unsigned int  seg_32bit:1;
    unsigned int  contents:2;
    unsigned int  read_exec_only:1;
    unsigned int  limit_in_pages:1;
    unsigned int  seg_not_present:1;
    unsigned int  useable:1;
#ifdef __x86_64__
    unsigned int  lm:1;
#endif
};
</pre><p><b>get_thread_area</b>() reads the GDT entry indicated by <i>u_info-&gt;entry_number</i> and fills in the rest of the fields in <i>u_info</i>.</p>
<p><b>set_thread_area</b>() sets a TLS entry in the GDT.</p>
<p>The TLS array entry set by <b>set_thread_area</b>() corresponds to the value of <i>u_info-&gt;entry_number</i> passed in by the user. If this value is in bounds, <b>set_thread_area</b>() writes the TLS descriptor pointed to by <i>u_info</i> into the thread's TLS array.</p>
<p>When <b>set_thread_area</b>() is passed an <i>entry_number</i> of -1, it searches for a free TLS entry. If <b>set_thread_area</b>() finds a free TLS entry, the value of <i>u_info-&gt;entry_number</i> is set upon return to show which entry was changed.</p>
<p>A <i>user_desc</i> is considered &quot;empty&quot; if <i>read_exec_only</i> and <i>seg_not_present</i> are set to 1 and all of the other fields are 0. If an &quot;empty&quot; descriptor is passed to <b>set_thread_area</b>(), the corresponding TLS entry will be cleared. See BUGS for additional details.</p>
<p>Since Linux 3.19, <b>set_thread_area</b>() cannot be used to write non-present segments, 16-bit segments, or code segments, although clearing a segment is still acceptable.</p> <h2>RETURN VALUE</h2>
<p>On x86, these system calls return 0 on success, and -1 on failure, with <i>errno</i> set to indicate the error.</p>
<p>On C-SKY, MIPS and m68k, <b>set_thread_area</b>() always returns 0. On m68k, <b>get_thread_area</b>() returns the thread area pointer value (previously set via <b>set_thread_area</b>()).</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>u_info</i> is an invalid pointer.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>u_info-&gt;entry_number</i> is out of bounds.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><b>get_thread_area</b>() or <b>set_thread_area</b>() was invoked as a 64-bit system call.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>(<b>set_thread_area</b>()) A free TLS entry could not be located.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<dl> 
<dt><b>set_thread_area</b>()</dt> 
<dd>Linux 2.5.29.</dd> 
<dt><b>get_thread_area</b>()</dt> 
<dd>Linux 2.5.32.</dd>
</dl> <h2>NOTES</h2>
<p>These system calls are generally intended for use only by threading libraries.</p>
<p><b><a href="/docs/linux/man/2-arch_prctl/">arch_prctl</a></b>(2) can interfere with <b>set_thread_area</b>() on x86. See <b><a href="/docs/linux/man/2-arch_prctl/">arch_prctl</a></b>(2) for more details. This is not normally a problem, as <b><a href="/docs/linux/man/2-arch_prctl/">arch_prctl</a></b>(2) is normally used only by 64-bit programs.</p>
<p>On MIPS, the current value of the thread area pointer can be obtained using the instruction:</p>

<pre>rdhwr dest, $29
</pre><p>This instruction traps and is handled by kernel.</p> <h2>BUGS</h2>
<p>On 64-bit kernels before Linux 3.19, one of the padding bits in <i>user_desc</i>, if set, would prevent the descriptor from being considered empty (see <b><a href="/docs/linux/man/2-modify_ldt/">modify_ldt</a></b>(2)). As a result, the only reliable way to clear a TLS entry is to use <b><a href="/docs/linux/man/3-memset/">memset</a></b>(3) to zero the entire <i>user_desc</i> structure, including padding bits, and then to set the <i>read_exec_only</i> and <i>seg_not_present</i> bits. On Linux 3.19, a <i>user_desc</i> consisting entirely of zeros except for <i>entry_number</i> will also be interpreted as a request to clear a TLS entry, but this behaved differently on older kernels.</p>
<p>Prior to Linux 3.19, the DS and ES segment registers must not reference TLS entries.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-arch_prctl/">arch_prctl</a></b>(2), <b><a href="/docs/linux/man/2-modify_ldt/">modify_ldt</a></b>(2), <b><a href="/docs/linux/man/2-ptrace/">ptrace</a></b>(2) (<b>PTRACE_GET_THREAD_AREA</b> and <b>PTRACE_SET_THREAD_AREA</b>)</p>
