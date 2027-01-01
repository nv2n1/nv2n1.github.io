---
title: "if_sf(4)"
name: "if_sf"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_sf/"
description: "sf – Adaptec AIC-6915 \"Starfire\" PCI Fast Ethernet adapter driver"
---

<p><code>sf</code> – Adaptec AIC-6915 &quot;Starfire&quot; PCI Fast Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device sf</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_sf_load="YES"</code></pre><h2>DEPRECATION NOTICE</h2>
<p>The <code>sf</code> driver is not present in FreeBSD 13.0 and later. See https://github.com/freebsd/fcp/blob/master/fcp-0101.md for more information.</p> <h2>DESCRIPTION</h2>
<p>The <code>sf</code> driver provides support for Adaptec Duralink Fast Ethernet adapters based on the Adaptec AIC-6915 &quot;Starfire&quot; chipset.</p>
<p>The AIC-6915 is a bus master controller with an MII interface. It supports high and low priority transmit and receive queues, TCP/IP checksum offload, multiple DMA descriptor formats and both polling and producer/consumer DMA models. The AIC-6915 receive filtering options include a 16 entry perfect filter, a 512-bit hash table for multicast addresses, a 512-bit hash table for priority address matching and VLAN filtering. An external MII-compliant transceiver is required for media interfacing.</p>
<p>Multiport adapters consist of several AIC-6915 controllers connected via a PCI to PCI bridge. Each controller is treated as a separate interface by the <code>sf</code> driver.</p>
<p>The <code>sf</code> driver supports the following media types:</p>
<dl> 
<dt>autoselect</dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to the /etc/rc.conf file.</dd> 
<dt>10baseT/UTP</dt> 
<dd>Set 10Mbps operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd> 
<dt>100baseTX</dt> 
<dd>Set 100Mbps (Fast Ethernet) operation. The <var>mediaopt</var> option can also be used to select either <var>full-duplex</var> or <var>half-duplex</var> modes.</dd>
</dl>
<p>The <code>sf</code> driver supports the following media options:</p>
<dl> 
<dt>full-duplex</dt> 
<dd>Force full duplex operation</dd> 
<dt>half-duplex</dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>sf</code> driver include:</p>

<ul> <li>ANA-62011 64-bit single port 10/100baseTX adapter</li> <li>ANA-62022 64-bit dual port 10/100baseTX adapter</li> <li>ANA-62044 64-bit quad port 10/100baseTX adapter</li> <li>ANA-69011 32-bit single port 10/100baseTX adapter</li> <li>ANA-62020 64-bit single port 100baseFX adapter</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.sf.%d.int_mod</var></dt> 
<dd>Maximum amount of time to delay interrupt processing in units of 102.4us. The accepted range is 0 to 31, the default value is 1 (102.4us). Value 0 completely disables the interrupt moderation. The interface does not need to be brought down and up again before a change takes effect.</dd> 
<dt><var>dev.sf.%d.stats</var></dt> 
<dd>Display lots of useful MAC counters maintained in the driver.</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>sf%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred. This may happen if the PCI BIOS not configured the device, which may be because the BIOS has been configured for a &quot;Plug and Play&quot; operating system. The &quot;Plug and Play OS&quot; setting in the BIOS should be set to &quot;no&quot; or &quot;off&quot; in order for PCI devices to work properly with FreeBSD.</dd> 
<dt>sf%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred. This may happen if the PCI BIOS not configured the device, which may be because the BIOS has been configured for a &quot;Plug and Play&quot; operating system. The &quot;Plug and Play OS&quot; setting in the BIOS should be set to &quot;no&quot; or &quot;off&quot; in order for PCI devices to work properly with FreeBSD.</dd> 
<dt>sf%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>sf%d: no memory for softc struct!</dt> 
<dd>The driver failed to allocate memory for per-device instance information during initialization.</dd> 
<dt>sf%d: failed to enable I/O ports/memory mapping!</dt> 
<dd>The driver failed to initialize PCI I/O port or shared memory access. This might happen if the card is not in a bus-master slot.</dd> 
<dt>sf%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), polling(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>The Adaptec AIC-6915 Programmer's Manual, <a href="http://download.adaptec.com/pdfs/user_guides/aic6915_pg.pdf">http://download.adaptec.com/pdfs/user_guides/aic6915_pg.pdf</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>sf</code> device driver first appeared in FreeBSD 3.0.</p> <h2>AUTHORS</h2>
<p>The <code>sf</code> driver was written by Bill Paul &lt;<a href="mailto:wpaul@ctr.columbia.edu">wpaul@ctr.columbia.edu</a>&gt;.</p>
