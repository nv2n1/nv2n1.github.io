---

title: "cacheflush(2)"
name: "cacheflush"
section: "2"
letter: "c"
url: "/docs/linux/man/2-cacheflush/"
description: "cacheflush – flush contents of instruction and/or data cache"
---

<p>cacheflush – flush contents of instruction and/or data cache</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/cachectl.h&gt;
int cacheflush(int nbytes;
               void addr[nbytes], int nbytes, int cache);</code></pre><p>Note: On some architectures, there is no glibc wrapper for this system call; see VERSIONS.</p><h2>DESCRIPTION</h2>
<p><b>cacheflush</b>() flushes the contents of the indicated cache(s) for the user addresses in the range <i>addr</i> to <i>(addr+nbytes-1)</i>. <i>cache</i> may be one of:</p>
<dl> 
<dt><b>ICACHE</b></dt> 
<dd>Flush the instruction cache.</dd> 
<dt><b>DCACHE</b></dt> 
<dd>Write back to memory and invalidate the affected valid cache lines.</dd> 
<dt><b>BCACHE</b></dt> 
<dd>Same as <b>(ICACHE|DCACHE)</b>.</dd>
</dl> <h2>RETURN VALUE</h2>
<p><b>cacheflush</b>() returns 0 on success. On error, it returns -1 and sets <i>errno</i> to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EFAULT</b></dt> 
<dd>Some or all of the address range <i>addr</i> to <i>(addr+nbytes-1)</i> is not accessible.</dd> 
<dt><b>EINVAL</b></dt> 
<dd><i>cache</i> is not one of <b>ICACHE</b>, <b>DCACHE</b>, or <b>BCACHE</b> (but see BUGS).</dd>
</dl> <h2>VERSIONS</h2>
<p><b>cacheflush</b>() should not be used in programs intended to be portable. On Linux, this call first appeared on the MIPS architecture, but nowadays, Linux provides a <b>cacheflush</b>() system call on some other architectures, but with different arguments.</p> <h3>Architecture-specific variants</h3>
<p>glibc provides a wrapper for this system call, with the prototype shown in SYNOPSIS, for the following architectures: ARC, CSKY, MIPS, and NIOS2.</p>
<p>On some other architectures, Linux provides this system call, with different arguments:</p>
<dl> 
<dt>M68K:</dt> 
<dd> <pre><b>int cacheflush(unsigned long </b><i>addr</i><b>, int </b><i>scope</i><b>, int </b><i>cache</i><b>,</b>
<b>               unsigned long </b><i>size</i><b>);</b></pre> </dd> 
<dt>SH:</dt> 
<dd> <pre><b>int cacheflush(unsigned long </b><i>addr</i><b>, unsigned long </b><i>size</i><b>, int </b><i>op</i><b>);</b></pre> </dd> 
<dt>NDS32:</dt> 
<dd> <pre><b>int cacheflush(unsigned int </b><i>start</i><b>, unsigned int </b><i>end</i><b>, int </b><i>cache</i><b>);</b></pre> </dd>
</dl>
<p>On the above architectures, glibc does not provide a wrapper for this system call; call it using <b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2).</p> <h3>GCC alternative</h3>
<p>Unless you need the finer grained control that this system call provides, you probably want to use the GCC built-in function <b>__builtin___clear_cache</b>(), which provides a portable interface across platforms supported by GCC and compatible compilers:</p>

<pre><b>void __builtin___clear_cache(void *</b><i>begin</i><b>, void *</b><i>end</i><b>);</b>
</pre><p>On platforms that don't require instruction cache flushes, <b>__builtin___clear_cache</b>() has no effect.</p>
<p><i>Note</i>: On some GCC-compatible compilers, the prototype for this built-in function uses <i>char *</i> instead of <i>void *</i> for the parameters.</p> <h2>STANDARDS</h2>
<p>Historically, this system call was available on all MIPS UNIX variants including RISC/os, IRIX, Ultrix, NetBSD, OpenBSD, and FreeBSD (and also on some non-UNIX MIPS operating systems), so that the existence of this call in MIPS operating systems is a de-facto standard.</p> <h2>BUGS</h2>
<p>Linux kernels older than Linux 2.6.11 ignore the <i>addr</i> and <i>nbytes</i> arguments, making this function fairly expensive. Therefore, the whole cache is always flushed.</p>
<p>This function always behaves as if <b>BCACHE</b> has been passed for the <i>cache</i> argument and does not do any error checking on the <i>cache</i> argument.</p>
