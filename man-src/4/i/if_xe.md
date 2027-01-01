---
title: "if_xe(4)"
name: "if_xe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_xe/"
description: "xe – Xircom PCMCIA Ethernet device driver"
---

<p><code>xe</code> – Xircom PCMCIA Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device xe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_xe_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>xe</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>xe</code> driver supports PCMCIA Ethernet adapters based on Xircom CE2- and CE3-class hardware. This includes devices made by Xircom along with various OEM manufacturers.</p>
<p>Please note that the <code>xe</code> driver only supports PCMCIA cards and their Ethernet functions. <code>xe</code> does not support the on-board modem device located on some version of the Ethernet/modem combo cards. In particular, Xircom RealPort2 cards are not supported by this driver.</p>
<p>The <code>xe</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of media type and options.</dd> 
<dt><code>10Base2/BNC</code></dt> 
<dd>Select 10Mbps operation on a BNC coaxial connector.</dd> 
<dt><code>10BaseT/UTP</code></dt> 
<dd>Select 10Mbps operation on a RJ-45 connector.</dd> 
<dt><code>100BaseTX</code></dt> 
<dd>Select 100Mbps operation.</dd>
</dl>
<p>Note that 100BaseTX operation is not available on CE2-class cards, while the 10Base2/BNC mode is only available on CE2-class cards. Full-duplex operation is currently not supported. For more information on configuring network interface devices, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>xe</code> driver supports the following cards:</p>

<ul> <li>Xircom CreditCard Ethernet (PS-CE2-10)</li> <li>Xircom CreditCard Ethernet + Modem 28 (PS-CEM-28)</li> <li>Xircom CreditCard Ethernet + Modem 33 (CEM33)</li> <li>Xircom CreditCard 10/100 (CE3, CE3B)</li> <li>Xircom CreditCard Ethernet 10/100 + Modem 56 (CEM56)</li> <li>Xircom RealPort Ethernet 10 (RE10)</li> <li>Xircom RealPort Ethernet 10/100 (RE100)</li> <li>Xircom RealPort Ethernet 10/100 + Modem 56 (REM56, REM56G)</li> <li>Accton Fast EtherCard-16 (EN2226)</li> <li>Compaq Microcom CPQ550 Ethernet/Modem PC Card</li> <li>Compaq Netelligent 10/100 PC Card (CPQ-10/100)</li> <li>Intel EtherExpress Pro/100 PC Card Mobile Adapter 16 (Pro/100 M16A)</li> <li>Intel EtherExpress Pro/100 LAN/Modem PC Card Adapter (Pro/100 M16B)</li>
</ul>
<p>Other similar devices using the same hardware may also be supported.</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>xe%d: Cannot allocate ioport</dt> 
 
<dt>xe%d: Cannot allocate irq</dt> 
<dd>A fatal initialization error occurred while attempting to allocate system resources for the card.</dd> 
<dt>xe%d: Unable to fix your %s combo card</dt> 
<dd>A fatal initialization error occurred while attempting to attach an Ethernet/modem combo card.</dd> 
<dt>xe%d: watchdog timeout: resetting card</dt> 
<dd>The card failed to generate an interrupt acknowledging a transmitted packet. May indicate a PCMCIA configuration problem.</dd> 
<dt>xe%d: no carrier</dt> 
<dd>The card has lost all contact with the network; this usually indicates a cable problem.</dd>
</dl> <h2>SEE ALSO</h2>
<p>pccard(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>xe</code> driver first appeared in FreeBSD 3.3.</p> <h2>AUTHORS</h2>
<p>The <code>xe</code> device driver was written by Scott Mitchell &lt;<a href="mailto:rsm@FreeBSD.org">rsm@FreeBSD.org</a>&gt;. This manual page was written by Scott Mitchell &lt;<a href="mailto:rsm@FreeBSD.org">rsm@FreeBSD.org</a>&gt;, and Tom Rhodes &lt;<a href="mailto:trhodes@FreeBSD.org">trhodes@FreeBSD.org</a>&gt;.</p> <h2>BUGS</h2>
<p>Supported devices will fail to attach on some machines using the NEWCARD PC Card framework.</p>
<p>Automatic media selection is usually unreliable.</p>
