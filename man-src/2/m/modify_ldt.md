---

title: "modify_ldt(2)"
name: "modify_ldt"
section: "2"
letter: "m"
url: "/docs/linux/man/2-modify_ldt/"
description: "modify_ldt – get or set a per-process LDT entry"
---

<p>modify_ldt – get or set a per-process LDT entry</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;asm/ldt.h&gt;         /* Definition of struct user_desc */
#include &lt;sys/syscall.h&gt;     /* Definition of SYS_* constants */
#include &lt;unistd.h&gt;
int syscall(unsigned long bytecount;
            SYS_modify_ldt, int func, void ptr[bytecount],
            unsigned long bytecount);</code></pre><p>Note: glibc provides no wrapper for modify_ldt(), necessitating the use of <a href="/docs/linux/man/2-syscall/">syscall</a>(2).</p><h2>DESCRIPTION</h2>
<p><b>modify_ldt</b>() reads or writes the local descriptor table (LDT) for a process. The LDT is an array of segment descriptors that can be referenced by user code. Linux allows processes to configure a per-process (actually per-mm) LDT. For more information about the LDT, see the Intel Software Developer's Manual or the AMD Architecture Programming Manual.</p>
<p>When <i>func</i> is 0, <b>modify_ldt</b>() reads the LDT into the memory pointed to by <i>ptr</i>. The number of bytes read is the smaller of <i>bytecount</i> and the actual size of the LDT, although the kernel may act as though the LDT is padded with additional trailing zero bytes. On success, <b>modify_ldt</b>() will return the number of bytes read.</p>
<p>When <i>func</i> is 1 or 0x11, <b>modify_ldt</b>() modifies the LDT entry indicated by <i>ptr-&gt;entry_number</i>. <i>ptr</i> points to a <i>user_desc</i> structure and <i>bytecount</i> must equal the size of this structure.</p>
<p>The <i>user_desc</i> structure is defined in <i>&lt;asm/ldt.h&gt;</i> as:</p>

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
};
</pre><p>In Linux 2.4 and earlier, this structure was named <i>modify_ldt_ldt_s</i>.</p>
<p>The <i>contents</i> field is the segment type (data, expand-down data, non-conforming code, or conforming code). The other fields match their descriptions in the CPU manual, although <b>modify_ldt</b>() cannot set the hardware-defined &quot;accessed&quot; bit described in the CPU manual.</p>
<p>A <i>user_desc</i> is considered &quot;empty&quot; if <i>read_exec_only</i> and <i>seg_not_present</i> are set to 1 and all of the other fields are 0. An LDT entry can be cleared by setting it to an &quot;empty&quot; <i>user_desc</i> or, if <i>func</i> is 1, by setting both <i>base</i> and <i>limit</i> to 0.</p>
<p>A conforming code segment (i.e., one with <i>contents==3</i>) will be rejected if <i>func</i> is 1 or if <i>seg_not_present</i> is 0.</p>
<p>When <i>func</i> is 2, <b>modify_ldt</b>() will read zeros. This appears to be a leftover from Linux 2.4.</p> <h2>RETURN VALUE</h2>
<p>On success, <b>modify_ldt</b>() returns either the actual number of bytes read (for reading) or 0 (for writing). On failure, <b>modify_ldt</b>() returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd><i>ptr</i> points outside the address space.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>ptr</i> is 0, or <i>func</i> is 1 and <i>bytecount</i> is not equal to the size of the structure <i>user_desc</i>, or <i>func</i> is 1 or 0x11 and the new LDT entry has invalid values.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd><i>func</i> is neither 0, 1, 2, nor 0x11.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>NOTES</h2>
<p><b>modify_ldt</b>() should not be used for thread-local storage, as it slows down context switches and only supports a limited number of threads. Threading libraries should use <b><a href="/docs/linux/man/2-set_thread_area/">set_thread_area</a></b>(2) or <b><a href="/docs/linux/man/2-arch_prctl/">arch_prctl</a></b>(2) instead, except on extremely old kernels that do not support those system calls.</p>
<p>The normal use for <b>modify_ldt</b>() is to run legacy 16-bit or segmented 32-bit code. Not all kernels allow 16-bit segments to be installed, however.</p>
<p>Even on 64-bit kernels, <b>modify_ldt</b>() cannot be used to create a long mode (i.e., 64-bit) code segment. The undocumented field &quot;lm&quot; in <i>user_desc</i> is not useful, and, despite its name, does not result in a long mode segment.</p> <h2>BUGS</h2>
<p>On 64-bit kernels before Linux 3.19, setting the &quot;lm&quot; bit in <i>user_desc</i> prevents the descriptor from being considered empty. Keep in mind that the &quot;lm&quot; bit does not exist in the 32-bit headers, but these buggy kernels will still notice the bit even when set in a 32-bit process.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-arch_prctl/">arch_prctl</a></b>(2), <b><a href="/docs/linux/man/2-set_thread_area/">set_thread_area</a></b>(2), <b><a href="/docs/linux/man/2-vm86/">vm86</a></b>(2)</p>
