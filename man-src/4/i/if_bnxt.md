---
title: "if_bnxt(4)"
name: "if_bnxt"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bnxt/"
description: "bnxt – Broadcom NetXtreme-C/NetXtreme-E Family Ethernet driver"
---

<p><code>bnxt</code> – Broadcom NetXtreme-C/NetXtreme-E Family Ethernet driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iflib device bnxt</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bnxt_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bnxt</code> driver provides support for various NICs based on the Broadcom BCM57301/2/4, and BCM57402/4/6 Ethernet controller chips.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>bnxt</code> driver provides support for various NICs based on the Broadcom NetXtreme-C and NetXtreme-E families of Gigabit Ethernet controller chips, including the following:</p>

<ul> <li>Broadcom BCM57301 NetXtreme-C 10Gb Ethernet Controller</li> <li>Broadcom BCM57302 NetXtreme-C 10Gb/25Gb Ethernet Controller</li> <li>Broadcom BCM57304 NetXtreme-C 10Gb/25Gb/40Gb/50Gb Ethernet Controller</li> <li>Broadcom BCM57304 NetXtreme-C Ethernet Virtual Function</li> <li>Broadcom BCM57314 NetXtreme-C Ethernet Virtual Function</li> <li>Broadcom BCM57402 NetXtreme-E 10Gb Ethernet Controller</li> <li>Broadcom BCM57402 NetXtreme-E Ethernet Partition</li> <li>Broadcom BCM57404 NetXtreme-E 10Gb/25Gb Ethernet Controller</li> <li>Broadcom BCM57404 NetXtreme-E Ethernet Virtual Function</li> <li>Broadcom BCM57404 NetXtreme-E Partition</li> <li>Broadcom BCM57406 NetXtreme-E 10GBASE-T Ethernet Controller</li> <li>Broadcom BCM57406 NetXtreme-E Partition</li> <li>Broadcom BCM57407 NetXtreme-E 10GBase-T Ethernet Controller</li> <li>Broadcom BCM57407 NetXtreme-E 25Gb Ethernet Controller</li> <li>Broadcom BCM57407 NetXtreme-E Partition</li> <li>Broadcom BCM57412 NetXtreme-E Partition</li> <li>Broadcom BCM57414 NetXtreme-E Ethernet Virtual Function</li> <li>Broadcom BCM57414 NetXtreme-E Partition</li> <li>Broadcom BCM57416 NetXtreme-E Partition</li> <li>Broadcom BCM57417 NetXtreme-E Ethernet Partition</li> <li>Broadcom BCM57454 NetXtreme-E 10Gb/25Gb/40Gb/50Gb/100Gb Ethernet</li>
</ul> <h2>SYSCTL VARIABLES</h2>
<p>These variables must be set before loading the driver, either via <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) or through the use of kenv(1). These are provided by the iflib(4) framework, and might be better documented there.</p>
<dl> 
<dt><var>dev.bnxt.X.iflib.override_nrxds</var></dt> 
<dd>Override the number of RX descriptors for each queue. The value is a comma separated list of three positive integers: the size of the completion ring, the size of the receive ring, and the size of the aggregation ring respectively. The completion ring should be at least the size of the aggregation ring plus four times the size of the receive ring. These numbers must be powers of two, and zero means to use the default. Defaults to 0,0,0.</dd> 
<dt><var>dev.bnxt.X.iflib.override_ntxds</var></dt> 
<dd>Override the number of TX descriptors for each queue. The value is a comma separated list of two positive integers: the size of the completion ring, and the size of the transmit ring respectively. The completion ring should be at least twice the size of the transmit ring. These numbers must be powers of two, and zero means to use the default. Defaults to 0,0.</dd> 
<dt><var>override_qs_enable</var></dt> 
<dd>When set, allows the number of transmit and receive queues to be different. If not set, the lower of the number of TX or RX queues will be used for both.</dd> 
<dt><var>override_nrxqs</var></dt> 
<dd>Set the number of RX queues. If zero, the number of RX queues is derived from the number of cores on the socket connected to the controller. Defaults to 0.</dd> 
<dt><var>override_ntxqs</var></dt> 
<dd>Set the number of TX queues. If zero, the number of TX queues is derived from the number of cores on the socket connected to the controller.</dd>
</dl>
<p>These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables can be changed at any time:</p>
<dl> 
<dt><var>dev.bnxt.X.vlan_only</var></dt> 
<dd>Require that incoming frames must have a VLAN tag on them that matches one that is configured for the NIC. Normally, both frames that have a matching VLAN tag and frames that have no VLAN tag are accepted. Defaults to 0.</dd> 
<dt><var>dev.bnxt.X.vlan_strip</var></dt> 
<dd>When non-zero the NIC strips VLAN tags on receive. Defaults to 0.</dd> 
<dt><var>dev.bnxt.X.rx_stall</var></dt> 
<dd>Enable buffering rather than dropping frames when there are no available host RX buffers for DMA. Defaults to 0.</dd> 
<dt><var>dev.bnxt.X.rss_type</var></dt> 
<dd>Comma-separated list of RSS hash types to support. Default is all types. Defaults to ipv4,tcp_ipv4,udp_ipv4,ipv6,tcp_ipv6,udp_ipv6.</dd> 
<dt><var>dev.bnxt.X.rss_key</var></dt> 
<dd>Current RSS key. Defaults to a randomly generated value which is generated for each device during attach.</dd> 
<dt><var>dev.bnxt.X.ver.hwrm_min_ver</var></dt> 
<dd>Minimum HWRM (HardWare Resource Manager) firmware API to support. If the firmware implements an older version, a warning will be printed, and the firmware should be upgraded. Defaults to 1.2.2.</dd>
</dl>
<p>These <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) variables are read-only:</p>
<dl> 
<dt><var>dev.bnxt.X.if_name</var></dt> 
<dd>Current interface name of the device. This will normally be <var>bnxtX</var>, but this can be changed using <code>ifconfig name</code>. This sysctl allows correlating an interface with a child of <var>dev.bnxt</var>.</dd> 
<dt><var>dev.bnxt.X.nvram.*</var></dt> 
<dd>Information about the NVRAM device which contains the device firmware.</dd> 
<dt><var>dev.bnxt.X.ver.*</var></dt> 
<dd>Version-related information about the device and firmware:</dd> 
<dt><var>dev.bnxt.X.ver.hwrm_if</var></dt> 
<dd>Supported HWRM API version of the currently running firmware.</dd> 
<dt><var>dev.bnxt.X.ver.driver_hwrm_if</var></dt> 
<dd>HWRM API version the driver was built to support.</dd> 
<dt><var>dev.bnxt.X.hwstats.*</var></dt> 
<dd>Per-queue statistics tracked by the hardware.</dd> 
<dt><var>dev.bnxt.X.hwstats.port_stats.*</var></dt> 
<dd>Per-port statistics tracked by the hardware.</dd> 
<dt><var>dev.bnxt.X.hwstats.rxq0.drop_pkts</var></dt> 
<dd>Number of packets dropped by hardware on queue zero. This number might seem high, but the count includes packets dropped due to incorrect destination MAC, unsubscribed multicast address, and other normal reasons to ignore Ethernet frames.</dd> 
<dt><var>dev.bnxt.X.hwstats.rxq0.tpa_*</var></dt> 
<dd>statistics related to HW LRO.</dd> 
<dt><var>dev.bnxt.X.hw_lro.*</var></dt> 
<dd>Enable / Disable HW LRO feature. Defaults to disable. Enabling HW LRO could cause issues when forwarding is enabled on host.</dd> 
<dt><var>dev.bnxt.X.fc</var></dt> 
<dd>Enable / Disable Flow Control feature. Defaults to Enable</dd>
</dl> <h2>DIAGNOSTICS</h2>
<dl> 
<dt>bnxt%d: %s command returned %s error.</dt> 
<dd>Device firmware rejected a command from the driver. There might be a driver/firmware HWRM API mismatch.</dd> 
<dt>bnxt%d: Timeout sending %s (timeout: %d) seq %d</dt> 
<dd>Device firmware unresponsive. A PCI device reset is likely needed.</dd> 
<dt>bnxt%d: Timeout sending %s (timeout: %d) msg {0x%x 0x%x} len:%d v: %d</dt> 
<dd>Partial firmware response. A PCI device reset is likely needed. <p>As of this writing, the system must be rebooted to initiate a PCI device reset.</p> </dd>
</dl> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), iflib(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bnxt</code> device driver first appeared in FreeBSD 11.1.</p> <h2>AUTHORS</h2>
<p>The <code>bnxt</code> driver was written by Jack Vogel &lt;<a href="mailto:jfvogel@gmail.com">jfvogel@gmail.com</a>&gt; and Stephen Hurd &lt;<a href="mailto:shurd@freebsd.org">shurd@freebsd.org</a>&gt;, and is currently maintained by Broadcom Limited &lt;<a href="mailto:freebsd.pdl@broadcom.com">freebsd.pdl@broadcom.com</a>&gt;.</p>
