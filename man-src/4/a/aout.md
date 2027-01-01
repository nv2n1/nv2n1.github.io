---
title: "aout(4)"
name: "aout"
section: "4"
letter: "a"
url: "/docs/linux/man/4-aout/"
description: "aout – kernel support for executing binary files in legacy a.out format"
---

<p><code>aout</code> – kernel support for executing binary files in legacy a.out format</p> <h2>SYNOPSIS</h2>
<pre><code>kldload a.out</code></pre><h2>DESCRIPTION</h2>
<p>The a.out(5) executable format was used before the release of FreeBSD 3.0. Since i386 was the only supported architecture at that time, a.out(5) executables can only be activated on platforms that support execution of i386 code, such as i386 and amd64.</p>
<p>To add kernel support for old syscalls and old syscall invocation methods, place the following options in the kernel configuration file:</p>
<p><code>options COMPAT_43</code>
<br/>
<code>options COMPAT_FREEBSD32</code></p>
<p>The <var>COMPAT_FREEBSD32</var> option is only required on 64-bit CPU architectures.</p>
<p>The <var>aout.ko</var> module needs to be loaded with the kldload(8) utility in order to support the a.out(5) image activator:</p>
<p><code>kldload aout</code></p>
<p>Alternatively, to load the module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p> <pre>aout_load=&quot;YES&quot;</pre> <p>The a.out(5) format was mainstream quite a long time ago. Reasonable default settings and security requirements of modern operating systems today contradict the default environment of that time and require adjustments of the system to mimic natural environment for old binaries.</p>
<p>The following <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) tunables are useful for this:</p> <dl> 
<dt><var>security.bsd.map_at_zero</var></dt> 
<dd>Set to 1 to allow mapping of process pages at address 0. Some very old <var>ZMAGIC</var> executable images require text mapping at address 0.</dd> 
<dt><var>kern.pid_max</var></dt> 
<dd>Old versions of FreeBSD used signed 16-bit type for <var>pid_t</var>. Current kernels use 32-bit type for <var>pid_t</var>, and allow process id's up to 99999. Such values cannot be represented by old <var>pid_t</var>, mostly causing issues for processes using <a href="/docs/linux/man/2-wait/">wait</a>(2) syscalls, for example shells. Set the sysctl to 30000 to work around the problem.</dd> 
<dt><var>kern.elf32.read_exec</var></dt> 
<dd>Set to 1 to force any accessible memory mapping performed by 32-bit process to allow execution, see <a href="/docs/linux/man/2-mmap/">mmap</a>(2). Old i386 CPUs did not have a bit in PTE which disallowed execution from the page, so many old programs did not specify <var>PROT_EXEC</var> even for mapping of executable code. The sysctl forces <var>PROT_EXEC</var> if mapping has any access allowed at all. The setting is only needed if the host architecture allows non-executable mappings.</dd>
</dl> <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/2-execve/">execve</a>(2), a.out(5), <a href="/docs/linux/man/5-elf/">elf</a>(5), <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8)</p> <h2>HISTORY</h2>
<p>The a.out(5) executable format was used on ancient AT&amp;T UNIX and served as the main executable format for FreeBSD from the beginning up to FreeBSD 2.2.9. In FreeBSD 3.0 it was superseded by <a href="/docs/linux/man/5-elf/">elf</a>(5).</p> <h2>AUTHORS</h2>
<p>The <code>aout</code> manual page was written by Konstantin Belousov &lt;<a href="mailto:kib@FreeBSD.org">kib@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>On 64bit architectures, not all wrappers for older syscalls are implemented.</p>
