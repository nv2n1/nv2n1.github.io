---
title: "cs(4)"
name: "cs"
section: "4"
letter: "c"
url: "/docs/linux/man/4-cs/"
description: "cs – Ethernet device driver"
---

<p><code>cs</code> – Ethernet device driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following line in your kernel configuration file:</p><p>device cs</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cs_load="YES"</code></pre><p>In /boot/device.hints: hint.cs.0.at="isa" hint.cs.0.port="0x300" hint.cs.0.irq="10" hint.cs.0.maddr="0xd000"</p><h2>DEPRECATION NOTICE</h2>
<p>The <code>cs</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>cs</code> driver provides support for ISA Ethernet adapters based on the Crystal Semiconductor CS8900 and CS8920 NICs. These devices are used on the IBM EtherJet ISA adapters and in many embedded applications where the high integration, small size and low cost of the CS89x0 family compensate for their drawbacks.</p>
<p>The <code>cs</code> driver will obtain configuration parameters either from /boot/device.hints or from the card. At least the I/O port number must be specified. Other parameters specified in /boot/device.hints will be used if present; the card may be soft-configured so these may be any valid value. Adapters based on the CS8920 normally offer PnP configuration and the driver will detect the IBM EtherJet and the CSC6040 adapters automatically.</p>
<p>Note that the CS8900 is limited to 4 IRQ values; these are normally implemented as 5, 10, 11 and 12. The CS8920 has no such limitation.</p>
<p>Memory-mapped and DMA operation are not supported at this time.</p>
<p>In addition to the ISA devices, the PC Card devices based on the CS889x0 family are also supported. The IBM EtherJet PCMCIA Card is the only known device based on this chip. The PC Card support does not need the above specific ISA hints to work. The PC Card support may not work for 10base2 (thinnet) connections and may bogusly claim to support 10base5 (there are no known cards that have an AUI necessary for 10base5 support on their dongles).</p> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>cs%d: full/half duplex negotiation timeout</dt> 
<dd>The attempt to negotiate duplex settings with the hub timed out. This may indicate a cabling problem or a faulty or incompatible hub.</dd> 
<dt>cs%d: failed to enable &lt;media&gt;</dt> 
<dd>The CS89x0 failed to select the nominated media, either because it is not present or not operating correctly.</dd> 
<dt>cs%d: No EEPROM, assuming defaults</dt> 
<dd>The CS89x0 does not have an EEPROM, or the EEPROM is hopelessly damaged. Operation will only be successful if the configuration entry lists suitable values for the adapter.</dd> 
<dt>cs%d: Invalid irq</dt> 
<dd>The IRQ specified in the configuration entry is not valid for the adapter.</dd> 
<dt>cs%d: Could not allocate memory for NIC</dt> 
<dd>There is a critical memory shortage. The adapter will not function.</dd> 
<dt>cs%d: Adapter has no media</dt> 
<dd>The adapter is not configured for a specific media type. The media type will have to be manually set.</dd> 
<dt>This is a %s, but LDN %d is disabled</dt> 
<dd>The PnP probe code found a recognised adapter, but the adapter is disabled.</dd> 
<dt>failed to read pnp parms</dt> 
<dd>A PnP adapter was found, but configuration parameters for it could not be read.</dd> 
<dt>failed to pnp card parameters</dt> 
<dd>The parameters obtained via PnP were not accepted by the driver. The adapter may not function.</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>AUTHORS</h2>
<p>The <code>cs</code> device driver was written by Maxim Bolotin and Oleg Sharoiko. This manpage was written by Michael Smith.</p> <h2>CAVEATS</h2>
<p>The CS89x0 family of adapters have a very small RAM buffer (4K). This may cause problems with extremely high network loads or bursty network traffic. In particular, NFS operations should be limited to 1k read/write transactions in order to avoid overruns.</p>
