---
title: "udbp(4)"
name: "udbp"
section: "4"
letter: "u"
url: "/docs/linux/man/4-udbp/"
description: "udbp – USB Double Bulk Pipe driver"
---

<p><code>udbp</code> – USB Double Bulk Pipe driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device udbp</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>udbp_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>udbp</code> driver provides support for host-to-host cables that contain at least two bulk pipes (one for each direction). This typically includes cables branded for use with <b>Windows USB Easy Transfer</b>, and many cables based on the Prolific PL2xx1 series of USB bridge chips. A useful (but non-comprehensive) list of compatible USB host cables is listed in the SEE ALSO section below.</p>
<p>It requires netgraph(4) to be available. This can be done either by adding <code>options NETGRAPH</code> to your kernel configuration file, or alternatively loading netgraph(4) as a module, either from /boot/loader.conf or from the command line, before the <code>udbp</code> module.</p> <h2>EXAMPLES</h2>
<p><code>options NETGRAPH</code></p>
<p><code>device udbp</code></p>
<p>Add the <code>udbp</code> driver to the kernel.</p>

<p><code>kldload netgraph</code></p>
<p><code>kldload udbp</code></p>
<p>Load the netgraph(4) module and then the <code>udbp</code> driver.</p>

<p><code>ngctl mkpeer udbp0: eiface data ether</code></p>
<p><code>ifconfig ngeth0 ether aa:dd:xx:xx:xx</code></p>
<p><code>ifconfig ngeth0 inet 169.254.x.x/16</code></p>
<p>Create a new Ethernet network interface node and connect its ether hook to the data hook of the <code>udbp</code> driver.</p>
<p>This enables FreeBSD to communicate with a Linux peer (e.g. using the <b>plusb</b> driver). The Linux node should be configured to prefer link-local IPv4 addresses (e.g. using Network Manager in Debian and Red Hat derived distributions).</p>
<p>Whilst both FreeBSD and Linux are able to interoperate by loosely following CDC EEM 1.0 in their behaviour, neither implementation has been expressly designed to follow its specification.</p> <h2>SEE ALSO</h2>
<p>netgraph(4), ng_eiface(4), ohci(4), uhci(4), usb(4), ngctl(8)</p>
<p><cite><i>Universal Serial Bus: Communications Class Subclass Specification for Ethernet Emulation Model Devices</i>, <i>USB Implementers Forum, Inc.</i>, Revision 1.0, <a href="http://www.usb.org/developers/docs/devclass_docs/CDC_EEM10.pdf">http://www.usb.org/developers/docs/devclass_docs/CDC_EEM10.pdf</a>, February 2, 2005.</cite></p>
<p><cite><i>Total Commander: Supported cables for USB cable connection</i>, <i>Ghisler Software GmbH.</i>, <a href="https://www.ghisler.com/cables/index.htm">https://www.ghisler.com/cables/index.htm</a>.</cite></p> <h2>CAVEATS</h2>
<p>The point-to-point nature and additional latency of USB host-host links makes them unsuitable as a &quot;drop-in&quot; replacement for an Ethernet LAN; for a USB 3.0 SuperSpeed cable, latency is comparable to 100BaseTX Ethernet (but often worse), with throughput comparable to 2.5GBASE-T.</p>
<p>However, their energy efficiency makes them attractive for embedded applications. A Plugable PL27A1 cable claims 24mA of USB3 bus power, as compared to 150mA for a typical USB 3.0 to Gigabit Ethernet interface.</p> <h2>HISTORY</h2>
<p>The <code>udbp</code> driver first appeared in FreeBSD 5.0.</p> <h2>BUGS</h2>
<p>The <code>udbp</code> driver does not support the special packets described in section 5.1 of the CDC EEM specification.</p> <h2>AUTHORS</h2>
<p>The <code>udbp</code> driver was written by Doug Ambrisko &lt;<a href="mailto:ambrisko@whistle.com">ambrisko@whistle.com</a>&gt;, Julian Elischer &lt;<a href="mailto:julian@FreeBSD.org">julian@FreeBSD.org</a>&gt; and Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt;.</p>
<p>This manual page was written by Nick Hibma &lt;<a href="mailto:n_hibma@FreeBSD.org">n_hibma@FreeBSD.org</a>&gt; and updated by Bruce Simpson &lt;<a href="mailto:bms@FreeBSD.org">bms@FreeBSD.org</a>&gt;.</p>
