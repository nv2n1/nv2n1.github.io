---
title: "xnb(4)"
name: "xnb"
section: "4"
letter: "x"
url: "/docs/linux/man/4-xnb/"
description: "xnb – Xen Paravirtualized Backend Ethernet Driver"
---

<p><code>xnb</code> – Xen Paravirtualized Backend Ethernet Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>options XENHVM device xenpci</p><h2>DESCRIPTION</h2>
<p>The <code>xnb</code> driver provides the back half of a paravirtualized xen(4) network connection. The netback and netfront drivers appear to their respective operating systems as Ethernet devices linked by a crossover cable. Typically, <code>xnb</code> will run on Domain 0 and the netfront driver will run on a guest domain. However, it is also possible to run <code>xnb</code> on a guest domain. It may be bridged or routed to provide the netfront domain access to other guest domains or to a physical network.</p>
<p>In most respects, the <code>xnb</code> device appears to the OS as any other Ethernet device. It can be configured at runtime entirely with <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8). In particular, it supports MAC changing, arbitrary MTU sizes, checksum offload for IP, UDP, and TCP for both receive and transmit, and TSO. However, see CAVEATS before enabling txcsum, rxcsum, or tso.</p> <h2>SYSCTL VARIABLES</h2>
<p>The following read-only variables are available via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8):</p>
<dl> 
<dt><var>dev.xnb.%d.dump_rings</var></dt> 
<dd>Displays information about the ring buffers used to pass requests between the netfront and netback. Mostly useful for debugging, but can also be used to get traffic statistics.</dd> 
<dt><var>dev.xnb.%d.unit_test_results</var></dt> 
<dd>Runs a builtin suite of unit tests and displays the results. Does not affect the operation of the driver in any way. Note that the test suite simulates error conditions; this will result in error messages being printed to the system log.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), xen(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>xnb</code> device driver first appeared in FreeBSD 10.0.</p> <h2>AUTHORS</h2>
<p>The <code>xnb</code> driver was written by Alan Somers &lt;<a href="mailto:asomers@FreeBSD.org">asomers@FreeBSD.org</a>&gt; and John Suykerbuyk.</p> <h2>CAVEATS</h2>
<p>Packets sent through Xennet pass over shared memory, so the protocol includes no form of link-layer checksum or CRC. Furthermore, Xennet drivers always report to their hosts that they support receive and transmit checksum offloading. They &quot;offload&quot; the checksum calculation by simply skipping it. That works fine for packets that are exchanged between two domains on the same machine. However, when a Xennet interface is bridged to a physical interface, a correct checksum must be attached to any packets bound for that physical interface. Currently, FreeBSD lacks any mechanism for an Ethernet device to inform the OS that newly received packets are valid even though their checksums are not. So if the netfront driver is configured to offload checksum calculations, it will pass non-checksumed packets to <code>xnb</code>, which must then calculate the checksum in software before passing the packet to the OS.</p>
<p>For this reason, it is recommended that if <code>xnb</code> is bridged to a physical interface, then transmit checksum offloading should be disabled on the netfront. The Xennet protocol does not have any mechanism for the netback to request the netfront to do this; the operator must do it manually.</p> <h2>BUGS</h2>
<p>The <code>xnb</code> driver does not properly checksum UDP datagrams that span more than one Ethernet frame. Nor does it correctly checksum IPv6 packets. To workaround that bug, disable transmit checksum offloading on the netfront driver.</p>
