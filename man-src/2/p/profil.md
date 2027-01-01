---
title: "profil(2)"
name: "profil"
section: "2"
letter: "p"
url: "/docs/linux/man/2-profil/"
description: "profil – control process profiling"
---

<p><code>profil</code> – control process profiling</p> <h2>LIBRARY</h2>
<p>Standard C Library (libc, -lc)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;unistd.h&gt;
int
profil(char *samples, size_t size, vm_offset_t offset, int scale);</code></pre><h2>DESCRIPTION</h2>
<p>The <code>profil</code>() system call enables or disables program counter profiling of the current process. If profiling is enabled, then at every profiling clock tick, the kernel updates an appropriate count in the <var>samples</var> buffer. The frequency of the profiling clock is recorded in the header in the profiling output file.</p>
<p>The buffer <var>samples</var> contains <var>size</var> bytes and is divided into a series of 16-bit bins. Each bin counts the number of times the program counter was in a particular address range in the process when a profiling clock tick occurred while profiling was enabled. For a given program counter address, the number of the corresponding bin is given by the relation:</p> <pre>[(pc - offset) / 2] * scale / 65536</pre> <p>The <var>offset</var> argument is the lowest address at which the kernel takes program counter samples. The <var>scale</var> argument ranges from 1 to 65536 and can be used to change the span of the bins. A scale of 65536 maps each bin to 2 bytes of address range; a scale of 32768 gives 4 bytes, 16384 gives 8 bytes and so on. Intermediate values provide approximate intermediate ranges. A <var>scale</var> value of 0 disables profiling.</p> <h2>RETURN VALUES</h2>
<p>The <code>profil</code>() function returns the value 0 if successful; otherwise the value -1 is returned and the global variable <var>errno</var> is set to indicate the error.</p> <h2>FILES</h2>
<dl> 
<dt>/usr/lib/gcrt0.o</dt> 
<dd>profiling C run-time startup file</dd> 
<dt>gmon.out</dt> 
<dd>conventional name for profiling output file</dd>
</dl> <h2>ERRORS</h2>
<p>The following error may be reported:</p>
<dl> 
<dt>[<code>EFAULT</code>]</dt> 
<dd>The buffer <var>samples</var> contains an invalid address.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/1-gprof/">gprof</a>(1)</p> <h2>HISTORY</h2>
<p>The <code>profil</code>() function appeared in Version 6 AT&amp;T UNIX.</p> <h2>BUGS</h2>
<p>This routine should be named <code>profile</code>().</p>
<p>The <var>samples</var> argument should really be a vector of type <var>unsigned short</var>.</p>
<p>The format of the gmon.out file is undocumented.</p>
