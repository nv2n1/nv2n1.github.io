---
title: "PR_MPX_DISABLE_MANAGEMENT(2)"
name: "pr_mpx_disable_management"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_mpx_disable_management/"
description: "PR_MPX_ENABLE_MANAGEMENT, PR_MPX_DISABLE_MANAGEMENT – enable or disable kernel management of Memory Protection eXtensions (MPX)"
---

<p>PR_MPX_ENABLE_MANAGEMENT, PR_MPX_DISABLE_MANAGEMENT – enable or disable kernel management of Memory Protection eXtensions (MPX)</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
[[deprecated]] int prctl(PR_MPX_ENABLE_MANAGEMENT, 0L, 0L, 0L, 0L);
[[deprecated]] int prctl(PR_MPX_DISABLE_MANAGEMENT, 0L, 0L, 0L, 0L);</code></pre><h2>DESCRIPTION</h2>
<p>Enable or disable kernel management of Memory Protection eXtensions (MPX) bounds tables.</p>
<p>MPX is a hardware-assisted mechanism for performing bounds checking on pointers. It consists of a set of registers storing bounds information and a set of special instruction prefixes that tell the CPU on which instructions it should do bounds enforcement. There is a limited number of these registers and when there are more pointers than registers, their contents must be &quot;spilled&quot; into a set of tables. These tables are called &quot;bounds tables&quot; and the MPX <b>prctl</b>() operations control whether the kernel manages their allocation and freeing.</p>
<p>When management is enabled, the kernel will take over allocation and freeing of the bounds tables. It does this by trapping the #BR exceptions that result at first use of missing bounds tables and instead of delivering the exception to user space, it allocates the table and populates the bounds directory with the location of the new table. For freeing, the kernel checks to see if bounds tables are present for memory which is not allocated, and frees them if so.</p>
<p>Before enabling MPX management using <b>PR_MPX_ENABLE_MANAGEMENT</b>, the application must first have allocated a user-space buffer for the bounds directory and placed the location of that directory in the <i>bndcfgu</i> register.</p>
<p>These calls fail if the CPU or kernel does not support MPX. Kernel support for MPX is enabled via the <b>CONFIG_X86_INTEL_MPX</b> configuration option. You can check whether the CPU supports MPX by looking for the <i>mpx</i> CPUID bit, like with the following command:</p>

<pre>cat /proc/cpuinfo | grep ' mpx '
</pre><p>A thread may not switch in or out of long (64-bit) mode while MPX is enabled.</p>
<p>All threads in a process are affected by these calls.</p>
<p>The child of a <b><a href="/docs/linux/man/2-fork/">fork</a></b>(2) inherits the state of MPX management. During <b><a href="/docs/linux/man/2-execve/">execve</a></b>(2), MPX management is reset to a state as if <b>PR_MPX_DISABLE_MANAGEMENT</b> had been called.</p> <h2>RETURN VALUE</h2>
<p>On success, 0 is returned. On error, -1 is returned, and <i>errno</i> is set to indicate the error.</p> <h2>ERRORS</h2>
<dl> 
<dt><b>ENXIO</b></dt> 
<dd>The kernel or the CPU does not support MPX management. Check that the kernel and processor have MPX support.</dd>
</dl> <h2>STANDARDS</h2>
<p>None.</p> <h2>HISTORY</h2>
<p>Linux 3.19. Removed in Linux 5.4. Only on x86.</p>
<p>Due to a lack of toolchain support, <b>PR_MPX_ENABLE_MANAGEMENT</b> and <b>PR_MPX_DISABLE_MANAGEMENT</b> are not supported in Linux 5.4 and later.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
<p>For further information on Intel MPX, see the kernel source file <i>Documentation/x86/intel_mpx.rst</i>.</p>
