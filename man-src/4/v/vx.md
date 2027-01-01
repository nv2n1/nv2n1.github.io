---
title: "vx(4)"
name: "vx"
section: "4"
letter: "v"
url: "/docs/linux/man/4-vx/"
description: "vx – 3Com EtherLink III / Fast EtherLink III (3c59x) Ethernet driver"
---

<p><code>vx</code> – 3Com EtherLink III / Fast EtherLink III (3c59x) Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device vx</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_vx_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>vx</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>vx</code> driver provides support for the 3Com “Vortex” chipset.</p>
<p>The medium selection can be influenced by the following link flags to the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) command:</p>

<dl> 
<dt><i>link0</i></dt> 
<dd>Use the AUI port.</dd> 
<dt><i>link1</i></dt> 
<dd>Use the BNC port.</dd> 
<dt><i>link2</i></dt> 
<dd>Use the UTP port.</dd>
</dl> <h2>HARDWARE</h2>
<p>The <code>vx</code> driver supports the following cards:</p>

<ul> <li>3Com 3c590 EtherLink III PCI</li> <li>3Com 3c595 Fast EtherLink III PCI in 10 Mbps mode</li>
</ul> <h2>DIAGNOSTICS</h2>
<p>All other diagnostics indicate either a hardware problem or a bug in the driver.</p> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>vx</code> device driver first appeared in FreeBSD 2.1. It was derived from the <code>ep</code> driver, from which it inherits most of its limitations.</p> <h2>AUTHORS</h2>
<p>The <code>vx</code> device driver and this manual page were written by Fred Gray &lt;<a href="mailto:fgray@rice.edu">fgray@rice.edu</a>&gt;, based on the work of Herb Peyerl and with the assistance of numerous others.</p> <h2>CAVEATS</h2>
<p>Some early-revision 3c590 cards are defective and suffer from many receive overruns, which cause lost packets. The author has attempted to implement a test for it based on the information supplied by 3Com, but the test resulted mostly in spurious warnings.</p>
<p>The performance of this driver is somewhat limited by the fact that it uses only polled-mode I/O and does not make use of the bus-mastering capability of the cards.</p> <h2>BUGS</h2>
<p>The <code>vx</code> driver is known not to reset the adapter correctly following a warm boot on some systems.</p>
<p>The <code>vx</code> driver has not been exhaustively tested with all the models of cards that it claims to support.</p>
