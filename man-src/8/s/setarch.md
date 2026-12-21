---
title: "setarch(8)"
name: "setarch"
section: "8"
letter: "s"
url: "/docs/linux/man/8-setarch/"
description: "setarch – change reported architecture in new program environment and/or set personality flags"
---

<p>setarch – change reported architecture in new program environment and/or set personality flags</p> <h2>SYNOPSIS</h2>
<p>setarch [arch] [options] [program [argument...]]</p><p>arch [options] [program [argument...]]</p><h2>DESCRIPTION</h2>
<p><b>setarch</b> modifies the execution domain and process personality flags.</p>
<p>The execution domain currently only affects the output of <b>uname -m</b>. For example, on an AMD64 system, running <b>setarch i386</b> <i>program</i> will cause <i>program</i> to see <b>i686</b> instead of <b>x86_64</b> as the machine type. The default <i>program</i> is <b>/bin/sh</b>.</p>
<p>Since version 2.33, the <i>arch</i> command-line argument is optional and <b>setarch</b> may be used to change personality flags (ADDR_LIMIT_3GB, SHORT_INODE, etc) without modification of the execution domain.</p> <h2>OPTIONS</h2>
<p><b>--list</b></p>
<p>List the architectures that <b>setarch</b> knows about. Whether <b>setarch</b> can actually set each of these architectures depends on the running kernel.</p>
<p><b>--show</b>[<b>=</b><i>personality</i>]</p>
<p>Show the currently active personality and flags. If the <i>personality</i> argument is provided, that personality is shown instead of the current one. <i>personality</i> is a hexadecimal number whose possible values are described in <b>sys/personality.h</b>.</p>
<p><b>-p</b>, <b>--pid=</b><i>pid</i></p>
<p>When used with <b>--show</b>, show the personality and flags of the specified process.</p>
<p><b>--uname-2.6</b></p>
<p>Causes the specified <i>program</i> to see a kernel version number beginning with 2.6. Turns on <b>UNAME26</b>.</p>
<p><b>-v</b>, <b>--verbose</b></p>
<p>Be verbose.</p>
<p><b>-3</b>, <b>--3gb</b></p>
<p>The specified <i>program</i> should use a maximum of 3GB of address space. Supported on x86. Turns on <b>ADDR_LIMIT_3GB</b>.</p>
<p><b>--4gb</b></p>
<p>This option has no effect. It is retained for backward compatibility only, and may be removed in future releases.</p>
<p><b>-B</b>, <b>--32bit</b></p>
<p>Limit the address space to 32 bits to emulate hardware. Supported on ARM and Alpha. Turns on <b>ADDR_LIMIT_32BIT</b>.</p>
<p><b>-F</b>, <b>--fdpic-funcptrs</b></p>
<p>Treat user-space function pointers to signal handlers as pointers to address descriptors. This option has no effect on architectures that do not support <b>FDPIC</b> ELF binaries. In kernel v4.14 support is limited to ARM, Blackfin, Fujitsu FR-V, and SuperH CPU architectures.</p>
<p><b>-I</b>, <b>--short-inode</b></p>
<p>Obsolete bug emulation flag. Turns on <b>SHORT_INODE</b>.</p>
<p><b>-L</b>, <b>--addr-compat-layout</b></p>
<p>Provide legacy virtual address space layout. Use when the <i>program</i> binary does not have <b>PT_GNU_STACK</b> ELF header. Turns on <b>ADDR_COMPAT_LAYOUT</b>.</p>
<p><b>-R</b>, <b>--addr-no-randomize</b></p>
<p>Disables randomization of the virtual address space. Turns on <b>ADDR_NO_RANDOMIZE</b>.</p>
<p><b>-S</b>, <b>--whole-seconds</b></p>
<p>Obsolete bug emulation flag. Turns on <b>WHOLE_SECONDS</b>.</p>
<p><b>-T</b>, <b>--sticky-timeouts</b></p>
<p>This makes <b><a href="/docs/linux/man/2-select/">select</a></b>(2), <b><a href="/docs/linux/man/2-pselect/">pselect</a></b>(2), and <b><a href="/docs/linux/man/2-ppoll/">ppoll</a></b>(2) system calls preserve the timeout value instead of modifying it to reflect the amount of time not slept when interrupted by a signal handler. Use when <i>program</i> depends on this behavior. For more details see the timeout description in <b><a href="/docs/linux/man/2-select/">select</a></b>(2) manual page. Turns on <b>STICKY_TIMEOUTS</b>.</p>
<p><b>-X</b>, <b>--read-implies-exec</b></p>
<p>If this is set then <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) <b>PROT_READ</b> will also add the <b>PROT_EXEC</b> bit - as expected by legacy x86 binaries. Notice that the ELF loader will automatically set this bit when it encounters a legacy binary. Turns on <b>READ_IMPLIES_EXEC</b>.</p>
<p><b>-Z</b>, <b>--mmap-page-zero</b></p>
<p>SVr4 bug emulation that will set <b><a href="/docs/linux/man/2-mmap/">mmap</a></b>(2) page zero as read-only. Use when <i>program</i> depends on this behavior, and the source code is not available to be fixed. Turns on <b>MMAP_PAGE_ZERO</b>.</p>
<p><b>-h</b>, <b>--help</b></p>
<p>Display help text and exit.</p>
<p><b>-V</b>, <b>--version</b></p>
<p>Display version and exit.</p> <h2>EXAMPLES</h2> <pre>setarch --addr-no-randomize mytestprog
setarch ppc32 rpmbuild --target=ppc --rebuild foo.src.rpm
setarch ppc32 -vL3 rpmbuild --target=ppc --rebuild bar.src.rpm
setarch ppc32 --32bit rpmbuild --target=ppc --rebuild foo.src.rpm
setarch --show
setarch --show=$(cat /proc/9284/personality)
setarch --show --pid 9284</pre> <h2>AUTHORS</h2>
<p><i>Elliot Lee</i> &lt;sopwith@redhat.com&gt;, <i>Jindrich Novy</i> &lt;jnovy@redhat.com&gt;, <i>Karel Zak</i> &lt;kzak@redhat.com&gt;</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-personality/">personality</a></b>(2), <b><a href="/docs/linux/man/2-select/">select</a></b>(2) *proc_pid_personality(5)</p> <h2>REPORTING BUGS</h2>
<p>For bug reports, use the <i>issue tracker</i> &lt;https://github.com/util-linux/util-linux/issues&gt;.</p> <h2>AVAILABILITY</h2>
<p>The <b>setarch</b> command is part of the util-linux package which can be downloaded from <i>Linux Kernel Archive</i> &lt;https://www.kernel.org/pub/linux/utils/util-linux/&gt;.</p>
