---
title: "xen(4)"
name: "xen"
section: "4"
letter: "x"
url: "/docs/linux/man/4-xen/"
description: "xen – Xen Hypervisor Guest (DomU) Support"
---

<p><code>xen</code> – Xen Hypervisor Guest (DomU) Support</p> <h2>SYNOPSIS</h2>
<p>To compile hardware-assisted virtualization (HVM) Xen guest support with para-virtualized drivers into an amd64 or i386 kernel, place the following lines in your kernel configuration file:</p><p>options XENHVM device xenpci</p><h2>DESCRIPTION</h2>
<p>The Xen Hypervisor allows multiple virtual machines to be run on a single computer system. When first released, Xen required that i386 kernels be compiled &quot;para-virtualized&quot; as the x86 instruction set was not fully virtualizable. Primarily, para-virtualization modifies the virtual memory system to use hypervisor calls (hypercalls) rather than direct hardware instructions to modify the TLB, although para-virtualized device drivers were also required to access resources such as virtual network interfaces and disk devices.</p>
<p>With later instruction set extensions from AMD and Intel to support fully virtualizable instructions, unmodified virtual memory systems can also be supported; this is referred to as hardware-assisted virtualization (HVM). HVM configurations may either rely on transparently emulated hardware peripherals, or para-virtualized drivers, which are aware of virtualization, and hence able to optimize certain behaviors to improve performance or semantics.</p>
<p>FreeBSD supports hardware-assisted virtualization (HVM) on both i386 and amd64 kernels.</p>
<p>Para-virtualized device drivers are required in order to support certain functionality, such as processing management requests, returning idle physical memory pages to the hypervisor, etc.</p> <h3>Xen DomU device drivers</h3>
<p>These para-virtualized drivers are supported:</p>
<dl> 
<dt><code>balloon</code></dt> 
<dd>Allow physical memory pages to be returned to the hypervisor as a result of manual tuning or automatic policy.</dd> 
<dt><code>blkback</code></dt> 
<dd>Exports local block devices or files to other Xen domains where they can then be imported via <code>blkfront</code>.</dd> 
<dt><code>blkfront</code></dt> 
<dd>Import block devices from other Xen domains as local block devices, to be used for file systems, swap, etc.</dd> 
<dt><code>console</code></dt> 
<dd>Export the low-level system console via the Xen console service.</dd> 
<dt><code>control</code></dt> 
<dd>Process management operations from Domain 0, including power off, reboot, suspend, crash, and halt requests.</dd> 
<dt><code>evtchn</code></dt> 
<dd>Expose Xen events via the /dev/xen/evtchn special device.</dd> 
<dt><code>netback</code></dt> 
<dd>Export local network interfaces to other Xen domains where they can be imported via <code>netfront</code>.</dd> 
<dt><code>netfront</code></dt> 
<dd>Import network interfaces from other Xen domains as local network interfaces, which may be used for IPv4, IPv6, etc.</dd> 
<dt><code>pcifront</code></dt> 
<dd>Allow physical PCI devices to be passed through into a PV domain.</dd> 
<dt><code>xenpci</code></dt> 
<dd>Represents the Xen PCI device, an emulated PCI device that is exposed to HVM domains. This device allows detection of the Xen hypervisor, and provides interrupt and shared memory services required to interact with the hypervisor.</dd>
</dl> <h3>Performance considerations</h3>
<p>In general, PV drivers will perform better than emulated hardware, and are the recommended configuration for HVM installations.</p>
<p>Using a hypervisor introduces a second layer of scheduling that may limit the effectiveness of certain FreeBSD scheduling optimisations. Among these is adaptive locking, which is no longer able to determine whether a thread holding a lock is in execution. It is recommended that adaptive locking be disabled when using Xen:</p> <pre><code>options NO_ADAPTIVE_MUTEXES</code>
<code>options NO_ADAPTIVE_RWLOCKS</code>
<code>options NO_ADAPTIVE_SX</code></pre> <h2>HISTORY</h2>
<p>Support for <code>xen</code> first appeared in FreeBSD 8.1.</p> <h2>AUTHORS</h2>
<p>FreeBSD support for Xen was first added by Kip Macy &lt;<a href="mailto:kmacy@FreeBSD.org">kmacy@FreeBSD.org</a>&gt; and Doug Rabson &lt;<a href="mailto:dfr@FreeBSD.org">dfr@FreeBSD.org</a>&gt;. Further refinements were made by Justin Gibbs &lt;<a href="mailto:gibbs@FreeBSD.org">gibbs@FreeBSD.org</a>&gt;, Adrian Chadd &lt;<a href="mailto:adrian@FreeBSD.org">adrian@FreeBSD.org</a>&gt;, and Colin Percival &lt;<a href="mailto:cperciva@FreeBSD.org">cperciva@FreeBSD.org</a>&gt;. This manual page was written by Robert Watson &lt;<a href="mailto:rwatson@FreeBSD.org">rwatson@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>FreeBSD is only able to run as a Xen guest (DomU) and not as a Xen host (Dom0).</p>
<p>As of this release, Xen PV DomU support is not heavily tested; instability has been reported during VM migration of PV kernels.</p>
<p>Certain PV driver features, such as the balloon driver, are under-exercised.</p>
