---
title: "if_ixl(4)"
name: "if_ixl"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_ixl/"
description: "ixl – Intel Ethernet 700 Series Driver"
---

<p><code>ixl</code> – Intel Ethernet 700 Series Driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device iflib device ixl</p><p>To load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_ixl_load="YES"</code></pre><h2>DESCRIPTION</h2> <h3>Features</h3>
<p>The <code>ixl</code> driver provides support for any PCI Express adapter or LOM (LAN On Motherboard) in the Intel Ethernet 700 Series. As of this writing, the series includes devices with these model numbers:</p>

<ul> <li>XL710 (40G)</li> <li>X710 (10G)</li> <li>XXV710 (25G)</li> <li>X722 (10G)</li>
</ul>
<p>The driver supports Jumbo Frames, TX/RX checksum offload, TCP segmentation offload (TSO), Large Receive Offload (LRO), VLAN tag insertion/extraction, VLAN checksum offload, VLAN TSO, and Receive Side Steering (RSS), all for both IPv4 and IPv6. For further hardware information and questions related to hardware requirements, see <a href="http://support.intel.com/">http://support.intel.com/</a>.</p>
<p>Support for Jumbo Frames is provided via the interface MTU setting. Selecting an MTU larger than 1500 bytes with the <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) utility configures the adapter to receive and transmit Jumbo Frames. The maximum MTU size for Jumbo Frames is 9706.</p>
<p>Offloads are also controlled via the interface, for instance, checksumming for both IPv4 and IPv6 can be set and unset, TSO4 and/or TSO6, and finally LRO can be set and unset.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h3>Additional Utilities</h3>
<p>There are additional tools available from Intel to help configure and update the adapters covered by this driver. These tools can be downloaded directly from Intel at <a href="https://downloadcenter.intel.com">https://downloadcenter.intel.com</a>, by searching for their names, or by installing certain packages:</p>
<ul> <li>To change the behavior of the QSFP+ ports on XL710 adapters, use the Intel QCU (QSFP+ configuration utility); installed by the <i>sysutils/intel-qcu</i> package.</li> <li>To update the firmware on an adapter, use the Intel Non-Volatile Memory (NVM) Update Utility; installed by the <i>sysutils/intel-nvmupdate</i> package.</li> <li>Drivers are provided by Intel outside of the FreeBSD kernel; install the <i>net/intel-ixl-kmod</i> package for the latest driver.</li>
</ul> <h2>HARDWARE</h2>
<p>Most adapters in the Intel Ethernet 700 Series with SFP+/SFP28/QSFP+ cages have firmware that requires that Intel qualified modules are used; these qualified modules are listed below. This qualification check cannot be disabled by the driver.</p>
<p>The <code>ixl</code> driver supports 40Gb Ethernet adapters with these QSFP+ modules:</p>

<ul> <li>Intel 4x10G/40G QSFP+ 40GBASE-SR4 E40GQSFPSR</li> <li>Intel 4x10G/40G QSFP+ 40GBASE-LR4 E40GQSFPLR</li>
</ul>
<p>The <code>ixl</code> driver supports 25Gb Ethernet adapters with these SFP28 modules:</p>

<ul> <li>Intel 10G/25G SFP28 25GBASE-SR E25GSFP28SR</li> <li>Intel 10G/25G SFP28 25GBASE-SR E25GSFP28SRX (Extended Temp)</li>
</ul>
<p>The <code>ixl</code> driver supports 25Gb and 10Gb Ethernet adapters with these SFP+ modules:</p>

<ul> <li>Intel 1G/10G SFP+ SR FTLX8571D3BCV-IT</li> <li>Intel 1G/10G SFP+ SR AFBR-703SDZ-IN2</li> <li>Intel 1G/10G SFP+ LR FTLX1471D3BCV-IT</li> <li>Intel 1G/10G SFP+ LR AFCT-701SDZ-IN2</li> <li>Intel 1G/10G SFP+ 10GBASE-SR E10GSFPSR</li> <li>Intel 10G SFP+ 10GBASE-SR E10GSFPSRX (Extended Temp)</li> <li>Intel 1G/10G SFP+ 10GBASE-LR E10GSFPLR</li>
</ul>
<p>Note that adapters also support all passive and active limiting direct attach cables that comply with SFF-8431 v4.1 and SFF-8472 v10.4 specifications.</p>
<p>This is not an exhaustive list; please consult product documentation for an up-to-date list of supported media.</p> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.ixl.rx_itr</var></dt> 
<dd>The RX interrupt rate value, set to 62 (124 usec) by default.</dd> 
<dt><var>hw.ixl.tx_itr</var></dt> 
<dd>The TX interrupt rate value, set to 122 (244 usec) by default.</dd> 
<dt><var>hw.ixl.i2c_access_method</var></dt> 
<dd>Access method that driver will use for I2C read and writes via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) or verbose <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8) information display: <pre>0 - best available method
1 - bit bang via I2CPARAMS register
2 - register read/write via I2CCMD register
3 - Use Admin Queue command (default best)</pre> <p>Using the Admin Queue is only supported on 710 devices with FW version 1.7 or newer. Set to 0 by default.</p> </dd> 
<dt><var>hw.ixl.enable_tx_fc_filter</var></dt> 
<dd>Filter out packets with Ethertype 0x8808 from being sent out by non-adapter sources. This prevents (potentially untrusted) software or iavf(4) devices from sending out flow control packets and creating a DoS (Denial of Service) event. Enabled by default.</dd> 
<dt><var>hw.ixl.enable_head_writeback</var></dt> 
<dd>When the driver is finding the last TX descriptor processed by the hardware, use a value written to memory by the hardware instead of scanning the descriptor ring for completed descriptors. Enabled by default; disable to mimic the TX behavior found in ixgbe(4).</dd>
</dl> <h2>SYSCTL PROCEDURES</h2>
<dl> 
<dt><var>dev.ixl.#.fc</var></dt> 
<dd>Sets the 802.3x flow control mode that the adapter will advertise on the link. A value of 0 disables flow control, 3 enables full, 1 is RX, and 2 is TX pause. <p>The negotiated flow control setting can be viewed in <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), in the interface's media field.</p> </dd> 
<dt><var>dev.ixl.#.advertise_speed</var></dt> 
<dd>Set the speeds that the interface will advertise on the link. <var>dev.ixl.#.supported_speeds</var> contains the speeds that are allowed to be set.</dd> 
<dt><var>dev.ixl.#.current_speed</var></dt> 
<dd>Displays the current speed.</dd> 
<dt><var>dev.ixl.#.fw_version</var></dt> 
<dd>Displays the current firmware and NVM versions of the adapter.</dd>
</dl> <h2>INTERRUPT STORMS</h2>
<p>It is important to note that 40G operation can generate high numbers of interrupts, often incorrectly being interpreted as a storm condition in the kernel. It is suggested that this be resolved by setting:</p>
<dl> 
<dt><var>hw.intr_storm_threshold: 0</var></dt> <dd style="width: auto;"> </dd>
</dl> <h2>IOVCTL OPTIONS</h2>
<p>The driver supports additional optional parameters for created VFs (Virtual Functions) when using iovctl(8):</p>
<dl> 
<dt>mac-addr (unicast-mac)</dt> 
<dd>Set the Ethernet MAC address that the VF will use. If unspecified, the VF will use a randomly generated MAC address.</dd> 
<dt>mac-anti-spoof (bool)</dt> 
<dd>Prevent the VF from sending Ethernet frames with a source address that does not match its own.</dd> 
<dt>allow-set-mac (bool)</dt> 
<dd>Allow the VF to set its own Ethernet MAC address</dd> 
<dt>allow-promisc (bool)</dt> 
<dd>Allow the VF to inspect all of the traffic sent to the port.</dd> 
<dt>num-queues (uint16_t)</dt> 
<dd>Specify the number of queues the VF will have. By default, this is set to the number of MSI-X vectors supported by the VF minus one.</dd>
</dl>
<p>An up to date list of parameters and their defaults can be found by using iovctl(8) with the -S option.</p> <h2>SUPPORT</h2>
<p>For general information and support, go to the Intel support website at: <a href="http://support.intel.com/">http://support.intel.com/</a>.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to <a href="mailto:freebsd@intel.com">freebsd@intel.com</a>.</p> <h2>SEE ALSO</h2>
<p>arp(4), iavf(4), iflib(4), netintro(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8), iovctl(8), iflib(9)</p> <h2>HISTORY</h2>
<p>The <code>ixl</code> device driver first appeared in FreeBSD 10.1. It was converted to use iflib(9) in FreeBSD 12.</p> <h2>AUTHORS</h2>
<p>The <code>ixl</code> driver was written by Jack Vogel &lt;<a href="mailto:jfv@freebsd.org">jfv@freebsd.org</a>&gt; and Eric Joyner &lt;<a href="mailto:erj@freebsd.org">erj@freebsd.org</a>&gt;.</p>
