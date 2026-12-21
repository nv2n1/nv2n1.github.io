---

title: "getauxval(3)"
name: "getauxval"
section: "3"
letter: "g"
url: "/docs/linux/man/3-getauxval/"
description: "getauxval – retrieve a value from the auxiliary vector"
---

<p>getauxval – retrieve a value from the auxiliary vector</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/auxv.h&gt;
unsigned long getauxval(unsigned long type);</code></pre><h2>DESCRIPTION</h2>
<p>The <b>getauxval</b>() function retrieves values from the auxiliary vector, a mechanism that the kernel's ELF binary loader uses to pass certain information to user space when a program is executed.</p>
<p>Each entry in the auxiliary vector consists of a pair of values: a type that identifies what this entry represents, and a value for that type. Given the argument <i>type</i>, <b>getauxval</b>() returns the corresponding value.</p>
<p>The value returned for each <i>type</i> is given in the following list. Not all <i>type</i> values are present on all architectures.</p>
<dl> 
<dt><b>AT_BASE</b></dt> 
<dd>The base address of the program interpreter (usually, the dynamic linker).</dd> 
<dt><b>AT_BASE_PLATFORM</b></dt> 
<dd>A pointer to a string (PowerPC and MIPS only). On PowerPC, this identifies the real platform; may differ from <b>AT_PLATFORM</b>. On MIPS, this identifies the ISA level (since Linux 5.7).</dd> 
<dt><b>AT_CLKTCK</b></dt> 
<dd>The frequency with which <b><a href="/docs/linux/man/2-times/">times</a></b>(2) counts. This value can also be obtained via <i>sysconf(_SC_CLK_TCK)</i>.</dd> 
<dt><b>AT_DCACHEBSIZE</b></dt> 
<dd>The data cache block size.</dd> 
<dt><b>AT_EGID</b></dt> 
<dd>The effective group ID of the thread.</dd> 
<dt><b>AT_ENTRY</b></dt> 
<dd>The entry address of the executable.</dd> 
<dt><b>AT_EUID</b></dt> 
<dd>The effective user ID of the thread.</dd> 
<dt><b>AT_EXECFD</b></dt> 
<dd>File descriptor of program.</dd> 
<dt><b>AT_EXECFN</b></dt> 
<dd>A pointer to a string containing the pathname used to execute the program.</dd> 
<dt><b>AT_FLAGS</b></dt> 
<dd>Flags (unused).</dd> 
<dt><b>AT_FPUCW</b></dt> 
<dd>Used FPU control word (SuperH architecture only). This gives some information about the FPU initialization performed by the kernel.</dd> 
<dt><b>AT_GID</b></dt> 
<dd>The real group ID of the thread.</dd> 
<dt><b>AT_HWCAP</b></dt> 
<dd>An architecture and ABI dependent bit-mask whose settings indicate detailed processor capabilities. The contents of the bit mask are hardware dependent (for example, see the kernel source file <i>arch/x86/include/asm/cpufeature.h</i> for details relating to the Intel x86 architecture; the value returned is the first 32-bit word of the array described there). A human-readable version of the same information is available via <i>/proc/cpuinfo</i>.</dd> 
<dt><b>AT_HWCAP2</b> (since glibc 2.18)</dt> 
<dd>Further machine-dependent hints about processor capabilities.</dd> 
<dt><b>AT_ICACHEBSIZE</b></dt> 
<dd>The instruction cache block size.</dd> 
<dt><b>AT_L1D_CACHEGEOMETRY</b></dt> 
<dd>Geometry of the L1 data cache, encoded with the cache line size in bytes in the bottom 16 bits and the cache associativity in the next 16 bits. The associativity is such that if N is the 16-bit value, the cache is N-way set associative.</dd> 
<dt><b>AT_L1D_CACHESIZE</b></dt> 
<dd>The L1 data cache size.</dd> 
<dt><b>AT_L1I_CACHEGEOMETRY</b></dt> 
<dd>Geometry of the L1 instruction cache, encoded as for <b>AT_L1D_CACHEGEOMETRY</b>.</dd> 
<dt><b>AT_L1I_CACHESIZE</b></dt> 
<dd>The L1 instruction cache size.</dd> 
<dt><b>AT_L2_CACHEGEOMETRY</b></dt> 
<dd>Geometry of the L2 cache, encoded as for <b>AT_L1D_CACHEGEOMETRY</b>.</dd> 
<dt><b>AT_L2_CACHESIZE</b></dt> 
<dd>The L2 cache size.</dd> 
<dt><b>AT_L3_CACHEGEOMETRY</b></dt> 
<dd>Geometry of the L3 cache, encoded as for <b>AT_L1D_CACHEGEOMETRY</b>.</dd> 
<dt><b>AT_L3_CACHESIZE</b></dt> 
<dd>The L3 cache size.</dd> 
<dt><b>AT_PAGESZ</b></dt> 
<dd>The system page size (the same value returned by <i>sysconf(_SC_PAGESIZE)</i>).</dd> 
<dt><b>AT_PHDR</b></dt> 
<dd>The address of the program headers of the executable.</dd> 
<dt><b>AT_PHENT</b></dt> 
<dd>The size of program header entry.</dd> 
<dt><b>AT_PHNUM</b></dt> 
<dd>The number of program headers.</dd> 
<dt><b>AT_PLATFORM</b></dt> 
<dd>A pointer to a string that identifies the hardware platform that the program is running on. The dynamic linker uses this in the interpretation of <i>rpath</i> values.</dd> 
<dt><b>AT_RANDOM</b></dt> 
<dd>The address of sixteen bytes containing a random value.</dd> 
<dt><b>AT_SECURE</b></dt> 
<dd>Has a nonzero value if this executable should be treated securely. Most commonly, a nonzero value indicates that the process is executing a set-user-ID or set-group-ID binary (so that its real and effective UIDs or GIDs differ from one another), or that it gained capabilities by executing a binary file that has capabilities (see <b><a href="/docs/linux/man/7-capabilities/">capabilities</a></b>(7)). Alternatively, a nonzero value may be triggered by a Linux Security Module. When this value is nonzero, the dynamic linker disables the use of certain environment variables (see <b>ld-linux.so</b>(8)) and glibc changes other aspects of its behavior. (See also <b><a href="/docs/linux/man/3-secure_getenv/">secure_getenv</a></b>(3).)</dd> 
<dt><b>AT_SYSINFO</b></dt> 
<dd>The entry point to the system call function in the vDSO. Not present/needed on all architectures (e.g., absent on x86-64).</dd> 
<dt><b>AT_SYSINFO_EHDR</b></dt> 
<dd>The address of a page containing the virtual Dynamic Shared Object (vDSO) that the kernel creates in order to provide fast implementations of certain system calls.</dd> 
<dt><b>AT_UCACHEBSIZE</b></dt> 
<dd>The unified cache block size.</dd> 
<dt><b>AT_UID</b></dt> 
<dd>The real user ID of the thread.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, <b>getauxval</b>() returns the value corresponding to <i>type</i>. If <i>type</i> is not found, 0 is returned.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENOENT</b> (since glibc 2.19)</dt> 
<dd>No entry corresponding to <i>type</i> could be found in the auxiliary vector.</dd>
</dl> <h2>ATTRIBUTES</h2>
<p>For an explanation of the terms used in this section, see <b><a href="/docs/linux/man/7-attributes/">attributes</a></b>(7).</p>
<table border="1" style="border-style: solid;"> <tr> <td><b>Interface</b></td> <td><b>Attribute</b></td> <td><b>Value</b></td> </tr> <tr> <td>getauxval ()</td> <td>Thread safety</td> <td>MT-Safe</td> </tr>
</table> <h2>STANDARDS</h2>
<p>GNU.</p> <h2>HISTORY</h2>
<p>glibc 2.16.</p> <h2>NOTES</h2>
<p>The primary consumer of the information in the auxiliary vector is the dynamic linker, <b>ld-linux.so</b>(8). The auxiliary vector is a convenient and efficient shortcut that allows the kernel to communicate a certain set of standard information that the dynamic linker usually or always needs. In some cases, the same information could be obtained by system calls, but using the auxiliary vector is cheaper.</p>
<p>The auxiliary vector resides just above the argument list and environment in the process address space. The auxiliary vector supplied to a program can be viewed by setting the <b>LD_SHOW_AUXV</b> environment variable when running a program:</p>

<pre>$ LD_SHOW_AUXV=1 sleep 1
</pre><p>The auxiliary vector of any process can (subject to file permissions) be obtained via <i>/proc/</i>pid<i>/auxv</i>; see <b><a href="/docs/linux/man/5-proc/">proc</a></b>(5) for more information.</p> <h2>BUGS</h2>
<p>Before the addition of the <b>ENOENT</b> error in glibc 2.19, there was no way to unambiguously distinguish the case where <i>type</i> could not be found from the case where the value corresponding to <i>type</i> was zero.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), <b><a href="/docs/linux/man/3-secure_getenv/">secure_getenv</a></b>(3), <b><a href="/docs/linux/man/7-vdso/">vdso</a></b>(7), <b>ld-linux.so</b>(8)</p>
