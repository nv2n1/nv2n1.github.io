---
title: "PAE(4)"
name: "pae"
section: "4"
letter: "p"
url: "/docs/linux/man/4-pae/"
description: "PAE – Physical Address Extensions"
---

<p><code>PAE</code> – Physical Address Extensions</p> <h2>SYNOPSIS</h2>
<pre><code>options PAE</code></pre><h2>DESCRIPTION</h2>
<p>The <code>PAE</code> option provides support for the physical address extensions capability of the Intel Pentium Pro and above CPUs, and allows for up to 64 gigabytes of memory to be used in systems capable of supporting it. With the <code>PAE</code> option, memory above 4 gigabytes is simply added to the general page pool. The system makes no distinction between memory above or below 4 gigabytes, and no specific facility is provided for a process or the kernel to access more memory than they would otherwise be able to access, through a sliding window or otherwise.</p> <h2>SEE ALSO</h2>
<p>smp(4), tuning(7), config(8), bus_dma(9)</p> <h2>HISTORY</h2>
<p>The <code>PAE</code> option first appeared in FreeBSD 4.9 and FreeBSD 5.1.</p> <h2>AUTHORS</h2>
<p>Jake Burkholder &lt;<a href="mailto:jake@FreeBSD.org">jake@FreeBSD.org</a>&gt;</p> <h2>BUGS</h2>
<p>Since KLD modules are not compiled with the same options headers that the kernel is compiled with, they must not be loaded into a kernel compiled with the <code>PAE</code> option.</p>
<p>Many devices or their device drivers are not capable of direct memory access to physical addresses above 4 gigabytes. In order to make use of direct memory access IO in a system with more than 4 gigabytes of memory when the <code>PAE</code> option is used, these drivers must use a facility for remapping or substituting physical memory which is not accessible to the device. One such facility is provided by the <code>busdma</code> interface. Device drivers which do not account for such devices will not work reliably in a system with more than 4 gigabytes of memory when the <code>PAE</code> option is used, and may cause data corruption. The PAE kernel configuration file includes the <code>PAE</code> option, and explicitly excludes all device drivers which are known to not work or have not been tested in a system with the <code>PAE</code> option and more than 4 gigabytes of memory.</p>
<p>Many parameters which determine how memory is used in the kernel are based on the amount of physical memory. The formulas used to determine the values of these parameters for specific memory configurations may not take into account the fact there may be more than 4 gigabytes of memory, and may not scale well to these memory configurations. In particular, it may be necessary to increase the amount of virtual address space available to the kernel, or to reduce the amount of a specific resource that is heavily used, in order to avoid running out of virtual address space. The <code>KVA_PAGES</code> option may be used to increase the kernel virtual address space, and the <var>kern.maxvnodes</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) may be used to decrease the number of vnodes allowed, an example of a resource that the kernel is likely to overallocate in large memory configurations. For optimal performance and stability it may be necessary to consult the tuning(7) manual page, and make adjustments to the parameters documented there.</p>
