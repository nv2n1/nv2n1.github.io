---
title: "if_jme(4)"
name: "if_jme"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_jme/"
description: "jme – JMicron Gigabit/Fast Ethernet driver"
---

<p><code>jme</code> – JMicron Gigabit/Fast Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device miibus device jme</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_jme_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>jme</code> device driver provides support for JMicron JMC25x PCI Express Gigabit Ethernet controllers and JMicron JMC26x PCI Express Fast Ethernet controllers.</p>
<p>All LOMs supported by the <code>jme</code> driver have TCP/UDP/IP checksum offload for both transmit and receive, TCP segmentation offload (TSO), hardware VLAN tag stripping/insertion features, Wake On Lan (WOL) and an interrupt coalescing/moderation mechanism as well as a 64-bit multicast hash filter.</p>
<p>The JMC25x also supports Jumbo Frames (up to 9216 bytes), which can be configured via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames.</p>
<p>The <code>jme</code> driver supports the following media types:</p>
<dl> 
<dt><code>autoselect</code></dt> 
<dd>Enable autoselection of the media type and options. The user can manually override the autoselected mode by adding media options to rc.conf(5).</dd> 
<dt><code>10baseT/UTP</code></dt> 
<dd>Set 10Mbps operation.</dd> 
<dt><code>100baseTX</code></dt> 
<dd>Set 100Mbps (Fast Ethernet) operation.</dd> 
<dt><code>1000baseTX</code></dt> 
<dd>Set 1000baseTX operation over twisted pair.</dd>
</dl>
<p>The <code>jme</code> driver supports the following media options:</p>
<dl> 
<dt><code>full-duplex</code></dt> 
<dd>Force full duplex operation.</dd> 
<dt><code>half-duplex</code></dt> 
<dd>Force half duplex operation.</dd>
</dl>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>jme</code> device driver provides support for the following Ethernet controllers:</p>

<ul> <li>JMicron JMC250 PCI Express Gigabit Ethernet controller</li> <li>JMicron JMC251 PCI Express Gigabit Ethernet with Card Read Host controller</li> <li>JMicron JMC260 PCI Express Fast Ethernet controller</li> <li>JMicron JMC261 PCI Express Gigabit Ethernet with Card Read Host controller</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.jme.msi_disable</var></dt> 
<dd>This tunable disables MSI support on the Ethernet hardware. The default value is 0.</dd> 
<dt><var>hw.jme.msix_disable</var></dt> 
<dd>This tunable disables MSI-X support on the Ethernet hardware. The default value is 0.</dd>
</dl> <h2>SYSCTL VARIABLES</h2>
<p>The following variables are available as both <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables and loader(8) tunables:</p>
<dl> 
<dt><var>dev.jme.%d.tx_coal_to</var></dt> 
<dd>This variable sets the maximum amount of time to delay before sending a Tx completion interrupt, in microseconds. The accepted range is 1 to 65535; the default is 100 (100us).</dd> 
<dt><var>dev.jme.%d.tx_coal_pkt</var></dt> 
<dd>This variable sets the maximum number of outgoing packets which may be coalesced together into a single Tx completion interrupt. The accepted range is 1 to 255; the default is 8.</dd> 
<dt><var>dev.jme.%d.rx_coal_to</var></dt> 
<dd>This variable sets the maximum amount of time to wait for additional packets to arrive (for possible packet coalescing) before firing an Rx completion interrupt, in microseconds. The accepted range is 1 to 65535; the default is 100 (100us).</dd> 
<dt><var>dev.jme.%d.rx_coal_pkt</var></dt> 
<dd>This variable sets the maximum number of incoming packets which may be coalesced into a single Rx completion interrupt. The accepted range is 1 to 255; the default is 2.</dd> 
<dt><var>dev.jme.%d.process_limit</var></dt> 
<dd>This variable sets the maximum number of events that will be processed in a single batch before the handler is requeued into a taskqueue. The accepted range is 10 to 255; the default value is 128 events. The interface does not need to be brought down and up again before a change takes effect.</dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), miibus(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>jme</code> driver was written by Pyun YongHyeon &lt;<a href="mailto:yongari@FreeBSD.org">yongari@FreeBSD.org</a>&gt;. It first appeared in FreeBSD 7.1.</p> <h2>CAVEATS</h2>
<p>The <code>jme</code> driver tries to avoid unnecessary station address reprogramming for controllers that use eFuse to store station address. The number of times that eFuse can be safely reprogrammed is 16 at most. In addition, there is no way to restore the factory default station address once the station address has been reprogrammed via eFuse. It is highly recommended not to reprogram the station address and it is the responsibility of the administrator to store the original station address in a safe place when station address is changed.</p>
<p>There are two known 1000baseT link establishment issues with JMC25x. If the full mask revision number of JMC25x controller is less than or equal to 4 and the link partner enabled the IEEE 802.3az Energy Efficient Ethernet feature, the controller will not be able to establish a 1000baseT link. Also, if the length of the cable is longer than 120 meters, the controller can not establish a 1000baseT link. The known workaround for these issues is to force manual link configuration with 100baseTX instead of relying on auto-negotiation. The full mask revision number of controller can be checked with the verbose kernel boot option. Use the lower nibble of the chip revision number to get the full mask revision of the controller.</p>
