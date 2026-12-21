---

title: "personality(2)"
name: "personality"
section: "2"
letter: "p"
url: "/docs/linux/man/2-personality/"
description: "personality – set the process execution domain"
---

<p>personality – set the process execution domain</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/personality.h&gt;
int personality(unsigned long persona);</code></pre><h2>DESCRIPTION</h2>
<p>Linux supports different execution domains, or personalities, for each process. Among other things, execution domains tell Linux how to map signal numbers into signal actions. The execution domain system allows Linux to provide limited support for binaries compiled under other UNIX-like operating systems.</p>
<p>If <i>persona</i> is not 0xffffffff, then <b>personality</b>() sets the caller's execution domain to the value specified by <i>persona</i>. Specifying <i>persona</i> as 0xffffffff provides a way of retrieving the current persona without changing it.</p>
<p>A list of the available execution domains can be found in <i>&lt;sys/personality.h&gt;</i>. The execution domain is a 32-bit value in which the top three bytes are set aside for flags that cause the kernel to modify the behavior of certain system calls so as to emulate historical or architectural quirks. The least significant byte is a value defining the personality the kernel should assume. The flag values are as follows:</p>
<dl> 
<dt><b>ADDR_COMPAT_LAYOUT</b> (since Linux 2.6.9)</dt> 
<dd>With this flag set, provide legacy virtual address space layout.</dd> 
<dt><b>ADDR_NO_RANDOMIZE</b> (since Linux 2.6.12)</dt> 
<dd>With this flag set, disable address-space-layout randomization.</dd> 
<dt><b>ADDR_LIMIT_32BIT</b> (since Linux 2.2)</dt> 
<dd>Limit the address space to 32 bits.</dd> 
<dt><b>ADDR_LIMIT_3GB</b> (since Linux 2.4.0)</dt> 
<dd>With this flag set, use 0xc0000000 as the offset at which to search a virtual memory chunk on <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2); otherwise use 0xffffe000. Applies to 32-bit x86 processes only.</dd> 
<dt><b>FDPIC_FUNCPTRS</b> (since Linux 2.6.11)</dt> 
<dd>User-space function pointers to signal handlers point to descriptors. Applies only to ARM if BINFMT_ELF_FDPIC and SuperH.</dd> 
<dt><b>MMAP_PAGE_ZERO</b> (since Linux 2.4.0)</dt> 
<dd>Map page 0 as read-only (to support binaries that depend on this SVr4 behavior).</dd> 
<dt><b>READ_IMPLIES_EXEC</b> (since Linux 2.6.8)</dt> 
<dd>With this flag set, <b>PROT_READ</b> implies <b>PROT_EXEC</b> for <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2).</dd> 
<dt><b>SHORT_INODE</b> (since Linux 2.4.0)</dt> 
<dd>No effect.</dd> 
<dt><b>STICKY_TIMEOUTS</b> (since Linux 1.2.0)</dt> 
<dd>With this flag set, <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), and <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2) do not modify the returned timeout argument when interrupted by a signal handler.</dd> 
<dt><b>UNAME26</b> (since Linux 3.1)</dt> 
<dd>Have <b><a href="/docs/linux/man/2-uname/">uname</a></b>(2) report a 2.6.(40+x) version number rather than a MAJOR.x version number. Added as a stopgap measure to support broken applications that could not handle the kernel version-numbering switch from Linux 2.6.x to Linux 3.x.</dd> 
<dt><b>WHOLE_SECONDS</b> (since Linux 1.2.0)</dt> 
<dd>No effect.</dd>
</dl>
<p>The available execution domains are:</p>
<dl> 
<dt><b>PER_BSD</b> (since Linux 1.2.0)</dt> 
<dd>BSD. (No effects.)</dd> 
<dt><b>PER_HPUX</b> (since Linux 2.4)</dt> 
<dd>Support for 32-bit HP/UX. This support was never complete, and was dropped so that since Linux 4.0, this value has no effect.</dd> 
<dt><b>PER_IRIX32</b> (since Linux 2.2)</dt> 
<dd>IRIX 5 32-bit. Never fully functional; support dropped in Linux 2.6.27. Implies <b>STICKY_TIMEOUTS</b>.</dd> 
<dt><b>PER_IRIX64</b> (since Linux 2.2)</dt> 
<dd>IRIX 6 64-bit. Implies <b>STICKY_TIMEOUTS</b>; otherwise no effect.</dd> 
<dt><b>PER_IRIXN32</b> (since Linux 2.2)</dt> 
<dd>IRIX 6 new 32-bit. Implies <b>STICKY_TIMEOUTS</b>; otherwise no effect.</dd> 
<dt><b>PER_ISCR4</b> (since Linux 1.2.0)</dt> 
<dd>Implies <b>STICKY_TIMEOUTS</b>; otherwise no effect.</dd> 
<dt><b>PER_LINUX</b> (since Linux 1.2.0)</dt> 
<dd>Linux.</dd> 
<dt><b>PER_LINUX32</b> (since Linux 2.2)</dt> 
<dd><b><a href="/docs/linux/man/2-uname/">uname</a></b>(2) returns the name of the 32-bit architecture in the <i>machine</i> field (&quot;i686&quot; instead of &quot;x86_64&quot;, &amp;c.).</dd>
<dd>Under ia64 (Itanium), processes with this personality don't have the O_LARGEFILE <b><a href="/docs/linux/man/2-open/">open</a></b>(2) flag forced.</dd> 
 
<dd>Under 64-bit ARM, setting this personality is forbidden if <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2)ing a 32-bit process would also be forbidden (cf. the allow_mismatched_32bit_el0 kernel parameter and <i>Documentation/arm64/asymmetric-32bit.rst</i>).</dd></dl>
<dl> 
<dt><b>PER_LINUX32_3GB</b> (since Linux 2.4)</dt> 
<dd>Same as <b>PER_LINUX32</b>, but implies <b>ADDR_LIMIT_3GB</b>.</dd> 
<dt><b>PER_LINUX_32BIT</b> (since Linux 2.0)</dt> 
<dd>Same as <b>PER_LINUX</b>, but implies <b>ADDR_LIMIT_32BIT</b>.</dd> 
<dt><b>PER_LINUX_FDPIC</b> (since Linux 2.6.11)</dt> 
<dd>Same as <b>PER_LINUX</b>, but implies <b>FDPIC_FUNCPTRS</b>.</dd> 
<dt><b>PER_OSF4</b> (since Linux 2.4)</dt> 
<dd>OSF/1 v4. No effect since Linux 6.1, which removed a.out binary support. Before, on alpha, would clear top 32 bits of iov_len in the user's buffer for compatibility with old versions of OSF/1 where iov_len was defined as. <i>int</i>.</dd> 
<dt><b>PER_OSR5</b> (since Linux 2.4)</dt> 
<dd>SCO OpenServer 5. Implies <b>STICKY_TIMEOUTS</b> and <b>WHOLE_SECONDS</b>; otherwise no effect.</dd> 
<dt><b>PER_RISCOS</b> (since Linux 2.3.7; macro since Linux 2.3.13)</dt> 
<dd>Acorn RISC OS/Arthur (MIPS). No effect. Up to Linux 4.0, would set the emulation altroot to <i>/usr/gnemul/riscos</i> (cf. <b>PER_SUNOS</b>, below). Before then, up to Linux 2.6.3, just Arthur emulation.</dd> 
<dt><b>PER_SCOSVR3</b> (since Linux 1.2.0)</dt> 
<dd>SCO UNIX System V Release 3. Same as <b>PER_OSR5</b>, but also implies <b>SHORT_INODE</b>.</dd> 
<dt><b>PER_SOLARIS</b> (since Linux 2.4)</dt> 
<dd>Solaris. Implies <b>STICKY_TIMEOUTS</b>; otherwise no effect.</dd> 
<dt><b>PER_SUNOS</b> (since Linux 2.4.0)</dt> 
<dd>Sun OS. Same as <b>PER_BSD</b>, but implies <b>STICKY_TIMEOUTS</b>. Prior to Linux 2.6.26, diverted library and dynamic linker searches to <i>/usr/gnemul</i>. Buggy, largely unmaintained, and almost entirely unused.</dd> 
<dt><b>PER_SVR3</b> (since Linux 1.2.0)</dt> 
<dd>AT&amp;T UNIX System V Release 3. Implies <b>STICKY_TIMEOUTS</b> and <b>SHORT_INODE</b>; otherwise no effect.</dd> 
<dt><b>PER_SVR4</b> (since Linux 1.2.0)</dt> 
<dd>AT&amp;T UNIX System V Release 4. Implies <b>STICKY_TIMEOUTS</b> and <b>MMAP_PAGE_ZERO</b>; otherwise no effect.</dd> 
<dt><b>PER_UW7</b> (since Linux 2.4)</dt> 
<dd>UnixWare 7. Implies <b>STICKY_TIMEOUTS</b> and <b>MMAP_PAGE_ZERO</b>; otherwise no effect.</dd> 
<dt><b>PER_WYSEV386</b> (since Linux 1.2.0)</dt> 
<dd>WYSE UNIX System V/386. Implies <b>STICKY_TIMEOUTS</b> and <b>SHORT_INODE</b>; otherwise no effect.</dd> 
<dt><b>PER_XENIX</b> (since Linux 1.2.0)</dt> 
<dd>XENIX. Implies <b>STICKY_TIMEOUTS</b> and <b>SHORT_INODE</b>; otherwise no effect.</dd>
</dl> <h2>RETURN VALUE</h2>
<p>On success, the previous <i>persona</i> is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>EINVAL</b></dt> 
<dd>The kernel was unable to change the personality.</dd>
</dl> <h2>STANDARDS</h2>
<p>Linux.</p> <h2>HISTORY</h2>
<p>Linux 1.1.20, glibc 2.3.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-setarch/">setarch</a></b>(8)</p>
