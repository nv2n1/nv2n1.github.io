---
title: "fwohci(4)"
name: "fwohci"
section: "4"
letter: "f"
url: "/docs/linux/man/4-fwohci/"
description: "fwohci – OHCI FireWire chipset device driver"
---

<p><code>fwohci</code> – OHCI FireWire chipset device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device firewire</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>firewire_load="YES"</code></pre><p>To disable physical access (see BUGS section for detail), put the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>hw.firewire.phydma_enable=0</code></pre><h2>HARDWARE</h2>
<p>The <code>fwohci</code> driver provides support for PCI/CardBus FireWire interface cards. The driver supports the following IEEE 1394 OHCI chipsets:</p>

<ul> <li>Adaptec AHA-894x/AIC-5800</li> <li>Apple Pangea</li> <li>Apple UniNorth</li> <li>Intel 82372FB</li> <li>IOGEAR GUF320</li> <li>Lucent / Agere FW322/323</li> <li>NEC uPD72861</li> <li>NEC uPD72870</li> <li>NEC uPD72871/2</li> <li>NEC uPD72873</li> <li>NEC uPD72874</li> <li>National Semiconductor CS4210</li> <li>Ricoh R5C551</li> <li>Ricoh R5C552</li> <li>Sony CX3022</li> <li>Sony i.LINK (CXD3222)</li> <li>Sun PCIO-2 (RIO 1394)</li> <li>Texas Instruments PCI4410A</li> <li>Texas Instruments PCI4450</li> <li>Texas Instruments PCI4451</li> <li>Texas Instruments TSB12LV22</li> <li>Texas Instruments TSB12LV23</li> <li>Texas Instruments TSB12LV26</li> <li>Texas Instruments TSB43AA22</li> <li>Texas Instruments TSB43AB21/A/AI/A-EP</li> <li>Texas Instruments TSB43AB22/A</li> <li>Texas Instruments TSB43AB23</li> <li>Texas Instruments TSB82AA2</li> <li>VIA Fire II (VT6306)</li>
</ul> <h2>SEE ALSO</h2>
<p>firewire(4), fwe(4), fwip(4), sbp(4), fwcontrol(8), kldload(8)</p> <h2>HISTORY</h2>
<p>The <code>fwohci</code> device driver first appeared in FreeBSD 5.0.</p> <h2>AUTHORS</h2>
<p>The <code>fwohci</code> device driver was written by Katsushi Kobayashi and Hidetoshi Shimokawa.</p> <h2>BUGS</h2>
<p>The driver allows physical access from any nodes on the bus by default. This means that any devices on the bus can read and modify any memory space which can be accessed by an IEEE 1394 OHCI chip. It is allowed mostly for sbp(4) devices. This should be changed to allow it only for specific devices. Anyway, FireWire is a bus and not expected to be connected with un-trustable devices because a node can monitor all the traffic.</p>
