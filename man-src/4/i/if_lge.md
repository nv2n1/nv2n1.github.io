---
title: "if_lge(4)"
name: "if_lge"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_lge/"
description: "lge – Level 1 LXT1001 NetCellerator PCI Gigabit Ethernet adapter driver"
---

<p><code>lge</code> – Level 1 LXT1001 NetCellerator PCI Gigabit Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device lge</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_lge_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>lge</code> driver provides support for various NICs based on the Level 1 LXT1001 NetCellerator Gigabit Ethernet controller chip.</p>
<p>The LXT1001 supports fiber PHYs and also a GMII port for use with 10/100/1000 copper PHYs, however there are currently no NICs on the market that use this feature.</p>
<p>The LXT1001 supports TCP/IP checksum offload for receive and VLAN-based filtering as well as a 64-bit multicast hash filter. It also supports jumbo frames, which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit jumbo frames. Using jumbo frames can greatly improve performance for certain tasks, such as file transfers and data streaming.</p>
<p>The <code>lge</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>1000baseSX</code></dt> 
<dd>Set 1000baseSX operation over fiber optic cable. Both <code>full-duplex</code> and <code>half-duplex</code> modes are supported.</dd>
</dl>
<p>The <code>lge</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>Adapters supported by the <code>lge</code> driver include:</p>

<ul> <li>SMC TigerCard 1000 (SMC9462SX)</li> <li>D-Link DGE-500SX</li>
</ul> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>lge%d: couldn't map memory</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>lge%d: couldn't map ports</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>lge%d: couldn't map interrupt</dt> 
<dd>A fatal initialization error has occurred.</dd> 
<dt>lge%d: no memory for softc struct!</dt> 
<dd>The driver failed to allocate memory for per-device instance information during initialization.</dd> 
<dt>lge%d: failed to enable memory mapping!</dt> 
<dd>The driver failed to initialize PCI shared memory mapping. This might happen if the card is not in a bus-master slot.</dd> 
<dt>lge%d: no memory for jumbo buffers!</dt> 
<dd>The driver failed to allocate memory for jumbo frames during initialization.</dd> 
<dt>lge%d: watchdog timeout</dt> 
<dd>The device has stopped responding to the network, or there is a problem with the network connection (cable).</dd>
</dl> <h2>SEE ALSO</h2>
<p>arp(4), miibus(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p>
<p><cite>Level 1 LXT1001 Programming Manual, <a href="https://www.FreeBSD.org/~wpaul/Level1/LXT1001SRM.pdf">https://www.FreeBSD.org/~wpaul/Level1/LXT1001SRM.pdf</a>.</cite></p> <h2>HISTORY</h2>
<p>The <code>lge</code> device driver first appeared in FreeBSD 4.4.</p> <h2>AUTHORS</h2>
<p>The <code>lge</code> driver was written by Bill Paul &lt;<a href="mailto:william.paul@windriver.com">william.paul@windriver.com</a>&gt;.</p>
