---
title: "if_vcxgbe(4)"
name: "if_vcxgbe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_vcxgbe/"
description: "cxgbe – Chelsio T4-, T5-, and T6-based 100Gb, 40Gb, 25Gb, 10Gb, and 1Gb Ethernet adapter driver"
---

<p><code>cxgbe</code> – Chelsio T4-, T5-, and T6-based 100Gb, 40Gb, 25Gb, 10Gb, and 1Gb Ethernet adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device cxgbe</p><p>To load the driver as a module at boot time, place the following lines in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>t4fw_cfg_load="YES"
t5fw_cfg_load="YES"
t6fw_cfg_load="YES"
if_cxgbe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cxgbe</code> driver provides support for PCI Express Ethernet adapters based on the Chelsio Terminator 4, Terminator 5, and Terminator 6 ASICs (T4, T5, and T6). The driver supports Jumbo Frames, Transmit/Receive checksum offload, TCP segmentation offload (TSO), Large Receive Offload (LRO), VLAN tag insertion/extraction, VLAN checksum offload, VLAN TSO, and Receive Side Steering (RSS). For further hardware information and questions related to hardware requirements, see http://www.chelsio.com/.</p>
<p>The <code>cxgbe</code> driver uses different names for devices based on the associated ASIC:</p>
<table> <tr> <td><b>ASIC</b></td> <td><b>Port Name</b></td> <td><b>Parent Device</b></td> <td><b>Virtual Interface</b></td> </tr> <tr> <td>T4</td> <td>cxgbe</td> <td>t4nex</td> <td>vcxgbe</td> </tr> <tr> <td>T5</td> <td>cxl</td> <td>t5nex</td> <td>vcxl</td> </tr> <tr> <td>T6</td> <td>cc</td> <td>t6nex</td> <td>vcc</td> </tr>
</table>
<p>Loader tunables with the hw.cxgbe prefix apply to all cards. The driver provides sysctl MIBs for both ports and parent devices using the names above. For example, a T5 adapter provides port MIBs under dev.cxl and adapter-wide MIBs under dev.t5nex. References to sysctl MIBs in the remainder of this page use dev.&lt;port&gt; for port MIBs and dev.&lt;nexus&gt; for adapter-wide MIBs.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>cxgbe</code> driver supports 100Gb and 25Gb Ethernet adapters based on the T6 ASIC:</p>

<ul> <li>Chelsio T6225-CR</li> <li>Chelsio T6225-SO-CR</li> <li>Chelsio T62100-LP-CR</li> <li>Chelsio T62100-SO-CR</li> <li>Chelsio T62100-CR</li>
</ul>
<p>The <code>cxgbe</code> driver supports 40Gb, 10Gb and 1Gb Ethernet adapters based on the T5 ASIC:</p>

<ul> <li>Chelsio T580-CR</li> <li>Chelsio T580-LP-CR</li> <li>Chelsio T580-LP-SO-CR</li> <li>Chelsio T560-CR</li> <li>Chelsio T540-CR</li> <li>Chelsio T540-LP-CR</li> <li>Chelsio T522-CR</li> <li>Chelsio T520-LL-CR</li> <li>Chelsio T520-CR</li> <li>Chelsio T520-SO</li> <li>Chelsio T520-BT</li> <li>Chelsio T504-BT</li>
</ul>
<p>The <code>cxgbe</code> driver supports 10Gb and 1Gb Ethernet adapters based on the T4 ASIC:</p>

<ul> <li>Chelsio T420-CR</li> <li>Chelsio T422-CR</li> <li>Chelsio T440-CR</li> <li>Chelsio T420-BCH</li> <li>Chelsio T440-BCH</li> <li>Chelsio T440-CH</li> <li>Chelsio T420-SO</li> <li>Chelsio T420-CX</li> <li>Chelsio T420-BT</li> <li>Chelsio T404-BT</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5). There are multiple tunables that control the number of queues of various types. A negative value for such a tunable instructs the driver to create up to that many queues if there are enough CPU cores available.</p>
<dl> 
<dt><var>hw.cxgbe.ntxq</var></dt> 
<dd>Number of NIC tx queues used for a port. The default is 16 or the number of CPU cores in the system, whichever is less.</dd> 
<dt><var>hw.cxgbe.nrxq</var></dt> 
<dd>Number of NIC rx queues used for a port. The default is 8 or the number of CPU cores in the system, whichever is less.</dd> 
<dt><var>hw.cxgbe.nofldtxq</var></dt> 
<dd>Number of TOE tx queues used for a port. The default is 8 or the number of CPU cores in the system, whichever is less.</dd> 
<dt><var>hw.cxgbe.nofldrxq</var></dt> 
<dd>Number of TOE rx queues used for a port. The default is 2 or the number of CPU cores in the system, whichever is less.</dd> 
<dt><var>hw.cxgbe.num_vis</var></dt> 
<dd>Number of virtual interfaces (VIs) created for each port. Each virtual interface creates a separate network interface. The first virtual interface on each port is required and represents the primary network interface on the port. Additional virtual interfaces on a port are named using the Virtual Interface name from the table above. Additional virtual interfaces use a single pair of queues for rx and tx as well an additional pair of queues for TOE rx and tx. The default is 1.</dd> 
<dt><var>hw.cxgbe.holdoff_timer_idx</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.holdoff_timer_idx_ofld</var></dt> 
<dd>Timer index value used to delay interrupts. The holdoff timer list has the values 1, 5, 10, 50, 100, and 200 by default (all values are in microseconds) and the index selects a value from this list. holdoff_timer_idx_ofld applies to queues used for TOE rx. The default value is 1 which means the timer value is 5us. Different interfaces can be assigned different values at any time via the dev.&lt;port&gt;.X.holdoff_tmr_idx and dev.&lt;port&gt;.X.holdoff_tmr_idx_ofld sysctls.</dd> 
<dt><var>hw.cxgbe.holdoff_pktc_idx</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.holdoff_pktc_idx_ofld</var></dt> 
<dd>Packet-count index value used to delay interrupts. The packet-count list has the values 1, 8, 16, and 32 by default, and the index selects a value from this list. holdoff_pktc_idx_ofld applies to queues used for TOE rx. The default value is -1 which means packet counting is disabled and interrupts are generated based solely on the holdoff timer value. Different interfaces can be assigned different values via the dev.&lt;port&gt;.X.holdoff_pktc_idx and dev.&lt;port&gt;.X.holdoff_pktc_idx_ofld sysctls. These sysctls work only when the interface has never been marked up (as done by ifconfig up).</dd> 
<dt><var>hw.cxgbe.qsize_txq</var></dt> 
<dd>Number of entries in a transmit queue's descriptor ring. A buf_ring of the same size is also allocated for additional software queuing. See ifnet(9). The default value is 1024. Different interfaces can be assigned different values via the dev.&lt;port&gt;.X.qsize_txq sysctl. This sysctl works only when the interface has never been marked up (as done by ifconfig up).</dd> 
<dt><var>hw.cxgbe.qsize_rxq</var></dt> 
<dd>Number of entries in a receive queue's descriptor ring. The default value is 1024. Different interfaces can be assigned different values via the dev.&lt;port&gt;.X.qsize_rxq sysctl. This sysctl works only when the interface has never been marked up (as done by ifconfig up).</dd> 
<dt><var>hw.cxgbe.interrupt_types</var></dt> 
<dd>Permitted interrupt types. Bit 0 represents INTx (line interrupts), bit 1 MSI, and bit 2 MSI-X. The default is 7 (all allowed). The driver selects the best possible type out of the allowed types.</dd> 
<dt><var>hw.cxgbe.pcie_relaxed_ordering</var></dt> 
<dd>PCIe Relaxed Ordering. -1 indicates the driver should determine whether to enable or disable PCIe RO. 0 disables PCIe RO. 1 enables PCIe RO. 2 indicates the driver should not modify the PCIe RO setting. The default is -1.</dd> 
<dt><var>hw.cxgbe.fw_install</var></dt> 
<dd>0 prohibits the driver from installing a firmware on the card. 1 allows the driver to install a new firmware if internal driver heuristics indicate that the new firmware is preferable to the one already on the card. 2 instructs the driver to always install the new firmware on the card as long as it is compatible with the driver and is a different version than the one already on the card. The default is 1.</dd> 
<dt><var>hw.cxgbe.fl_pktshift</var></dt> 
<dd>Number of padding bytes inserted before the beginning of an Ethernet frame in the receive buffer. The default value is 0. A value of of 2 would ensure that the Ethernet payload (usually the IP header) is at a 4 byte aligned address. 0-7 are all valid values.</dd> 
<dt><var>hw.cxgbe.fl_pad</var></dt> 
<dd>A non-zero value ensures that writes from the hardware to a receive buffer are padded up to the specified boundary. The default is -1 which lets the driver pick a pad boundary. 0 disables trailer padding completely.</dd> 
<dt><var>hw.cxgbe.cong_drop</var></dt> 
<dd>Controls the hardware response to congestion. -1 disables congestion feedback and is not recommended. 0 instructs the hardware to backpressure its pipeline on congestion. This usually results in the port emitting PAUSE frames. 1 instructs the hardware to drop frames destined for congested queues.</dd> 
<dt><var>hw.cxgbe.pause_settings</var></dt> 
<dd>PAUSE frame settings. Bit 0 is rx_pause, bit 1 is tx_pause, bit 2 is pause_autoneg. rx_pause = 1 instructs the hardware to heed incoming PAUSE frames, 0 instructs it to ignore them. tx_pause = 1 allows the hardware to emit PAUSE frames when its receive FIFO reaches a high threshold, 0 prohibits the hardware from emitting PAUSE frames. pause_autoneg = 1 overrides the rx_pause and tx_pause bits and instructs the hardware to negotiate PAUSE settings with the link peer. The default is 7 (all three = 1). This tunable establishes the default PAUSE settings for all ports. Settings can be displayed and controlled on a per-port basis via the dev.&lt;port&gt;.X.pause_settings sysctl.</dd> 
<dt><var>hw.cxgbe.fec</var></dt> 
<dd>Forward Error Correction settings. -1 (default) means driver should automatically pick a value. 0 disables FEC. Finer grained control can be achieved by setting individual bits. Bit 0 enables RS FEC, bit 1 enables BASE-R FEC (aka Firecode FEC), bit 2 enables NO FEC, and bit 6 enables the FEC that is recommended by the transceiver/cable that is plugged in. These bits can be set together in any combination. This tunable establishes the default FEC settings for all ports. Settings can be displayed and controlled on a per-port basis via the dev.&lt;port&gt;.X.fec sysctl.</dd> 
<dt><var>hw.cxgbe.autoneg</var></dt> 
<dd>Link autonegotiation settings. This tunable establishes the default autonegotiation settings for all ports. Settings can be displayed and controlled on a per-port basis via the dev.&lt;port&gt;.X.autoneg sysctl. 0 disables autonegotiation. 1 enables autonegotiation. The default is -1 which lets the driver pick a value. dev.&lt;port&gt;.X.autoneg is -1 for port and module combinations that do not support autonegotiation.</dd> 
<dt><var>hw.cxgbe.buffer_packing</var></dt> 
<dd>Allow the hardware to deliver multiple frames in the same receive buffer opportunistically. The default is -1 which lets the driver decide. 0 or 1 explicitly disable or enable this feature.</dd> 
<dt><var>hw.cxgbe.largest_rx_cluster</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.safest_rx_cluster</var></dt> 
<dd>Sizes of rx clusters. Each of these must be set to one of the sizes available (usually 2048, 4096, 9216, and 16384) and largest_rx_cluster must be greater than or equal to safest_rx_cluster. The defaults are 16384 and 4096 respectively. The driver never attempts to allocate a receive buffer larger than largest_rx_cluster and falls back to allocating buffers of safest_rx_cluster size if an allocation larger than safest_rx_cluster fails. Note that largest_rx_cluster merely establishes a ceiling -- the driver is allowed to allocate buffers of smaller sizes.</dd> 
<dt><var>hw.cxgbe.config_file</var></dt> 
<dd>Select a pre-packaged device configuration file. A configuration file contains a recipe for partitioning and configuring the hardware resources on the card. This tunable is for specialized applications only and should not be used in normal operation. The configuration profile currently in use is available in the dev.&lt;nexus&gt;.X.cf and dev.&lt;nexus&gt;.X.cfcsum sysctls.</dd> 
<dt><var>hw.cxgbe.linkcaps_allowed</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.niccaps_allowed</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.toecaps_allowed</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.rdmacaps_allowed</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.iscsicaps_allowed</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.fcoecaps_allowed</var></dt> 
<dd>Disallowing capabilities provides a hint to the driver and firmware to not reserve hardware resources for that feature. Each of these is a bit field with a bit for each sub-capability within the capability. This tunable is for specialized applications only and should not be used in normal operation. The capabilities for which hardware resources have been reserved are listed in dev.&lt;nexus&gt;.X.*caps sysctls.</dd>
</dl> <h2>SUPPORT</h2>
<p>For general information and support, go to the Chelsio support website at: http://www.chelsio.com/.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to &lt;<a href="mailto:support@chelsio.com">support@chelsio.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), ccr(4), cxgb(4), cxgbev(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>cxgbe</code> device driver first appeared in FreeBSD 9.0. Support for T5 cards first appeared in FreeBSD 9.2 and FreeBSD 10.0. Support for T6 cards first appeared in FreeBSD 11.1 and FreeBSD 12.0.</p> <h2>AUTHORS</h2>
<p>The <code>cxgbe</code> driver was written by Navdeep Parhar &lt;<a href="mailto:np@FreeBSD.org">np@FreeBSD.org</a>&gt;.</p>
