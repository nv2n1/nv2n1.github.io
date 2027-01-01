---
title: "if_cxgbev(4)"
name: "if_cxgbev"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_cxgbev/"
description: "cxgbev – Chelsio T4-, T5-, and T6-based 100Gb, 40Gb, 25Gb, 10Gb, and 1Gb Ethernet VF driver"
---

<p><code>cxgbev</code> – Chelsio T4-, T5-, and T6-based 100Gb, 40Gb, 25Gb, 10Gb, and 1Gb Ethernet VF driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device cxgbe device cxgbev</p><p>To load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_cxgbev_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>cxgbev</code> driver provides support for Virtual Functions on PCI Express Ethernet adapters based on the Chelsio Terminator 4, Terminator 5, and Terminator 6 ASICs (T4, T5, and T6). The driver supports Jumbo Frames, Transmit/Receive checksum offload, TCP segmentation offload (TSO), Large Receive Offload (LRO), VLAN tag insertion/extraction, VLAN checksum offload, VLAN TSO, and Receive Side Steering (RSS). For further hardware information and questions related to hardware requirements, see http://www.chelsio.com/.</p>
<p>The <code>cxgbev</code> driver uses different names for devices based on the associated ASIC:</p>
<table> <tr> <td><b>ASIC</b></td> <td><b>Port Name</b></td> <td><b>Parent Device</b></td> </tr> <tr> <td>T4</td> <td>cxgbev</td> <td>t4vf</td> </tr> <tr> <td>T5</td> <td>cxlv</td> <td>t5vf</td> </tr> <tr> <td>T6</td> <td>ccv</td> <td>t6vf</td> </tr>
</table>
<p>Loader tunables with the hw.cxgbe prefix apply to VFs from all cards. The Physical Function driver for Chelsio Terminator adapters shares these tunables. The driver provides sysctl MIBs for both ports and parent devices using the names above. For example, a T5 VF provides port MIBs under dev.cxlv and parent device MIBs under dev.t5vf. References to sysctl MIBs in the remainder of this page use dev.&lt;port&gt; for port MIBs and dev.&lt;nexus&gt; for parent device MIBs.</p>
<p>For more information on configuring this device, see <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8).</p> <h2>HARDWARE</h2>
<p>The <code>cxgbev</code> driver supports Virtual Functions on 100Gb and 25Gb Ethernet adapters based on the T6 ASIC:</p>

<ul> <li>Chelsio T6225-CR</li> <li>Chelsio T6225-SO-CR</li> <li>Chelsio T62100-LP-CR</li> <li>Chelsio T62100-SO-CR</li> <li>Chelsio T62100-CR</li>
</ul>
<p>The <code>cxgbev</code> driver supports Virtual Functions on 40Gb, 10Gb and 1Gb Ethernet adapters based on the T5 ASIC:</p>

<ul> <li>Chelsio T580-CR</li> <li>Chelsio T580-LP-CR</li> <li>Chelsio T580-LP-SO-CR</li> <li>Chelsio T560-CR</li> <li>Chelsio T540-CR</li> <li>Chelsio T540-LP-CR</li> <li>Chelsio T522-CR</li> <li>Chelsio T520-LL-CR</li> <li>Chelsio T520-CR</li> <li>Chelsio T520-SO</li> <li>Chelsio T520-BT</li> <li>Chelsio T504-BT</li>
</ul>
<p>The <code>cxgbev</code> driver supports Virtual Functions on 10Gb and 1Gb Ethernet adapters based on the T4 ASIC:</p>

<ul> <li>Chelsio T420-CR</li> <li>Chelsio T422-CR</li> <li>Chelsio T440-CR</li> <li>Chelsio T420-BCH</li> <li>Chelsio T440-BCH</li> <li>Chelsio T440-CH</li> <li>Chelsio T420-SO</li> <li>Chelsio T420-CX</li> <li>Chelsio T420-BT</li> <li>Chelsio T404-BT</li>
</ul> <h2>LOADER TUNABLES</h2>
<p>Tunables can be set at the loader(8) prompt before booting the kernel or stored in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5).</p>
<dl> 
<dt><var>hw.cxgbe.ntxq</var></dt> 
<dd>Number of tx queues used for a port. The default is 16 or the number of CPU cores in the system, whichever is less.</dd> 
<dt><var>hw.cxgbe.nrxq</var></dt> 
<dd>Number of rx queues used for a port. The default is 8 or the number of CPU cores in the system, whichever is less.</dd> 
<dt><var>hw.cxgbe.holdoff_timer_idx</var></dt> 
<dd>Timer index value used to delay interrupts. The holdoff timer list has the values 1, 5, 10, 50, 100, and 200 by default (all values are in microseconds) and the index selects a value from this list. The default value is 1 which means the timer value is 5us. Different interfaces can be assigned different values at any time via the dev.&lt;port&gt;.X.holdoff_tmr_idx sysctl.</dd> 
<dt><var>hw.cxgbe.holdoff_pktc_idx</var></dt> 
<dd>Packet-count index value used to delay interrupts. The packet-count list has the values 1, 8, 16, and 32 by default, and the index selects a value from this list. The default value is -1 which means packet counting is disabled and interrupts are generated based solely on the holdoff timer value. Different interfaces can be assigned different values via the dev.&lt;port&gt;.X.holdoff_pktc_idx sysctl. This sysctl works only when the interface has never been marked up (as done by ifconfig up).</dd> 
<dt><var>hw.cxgbe.qsize_txq</var></dt> 
<dd>Number of entries in a transmit queue's descriptor ring. A buf_ring of the same size is also allocated for additional software queuing. See ifnet(9). The default value is 1024. Different interfaces can be assigned different values via the dev.&lt;port&gt;.X.qsize_txq sysctl. This sysctl works only when the interface has never been marked up (as done by ifconfig up).</dd> 
<dt><var>hw.cxgbe.qsize_rxq</var></dt> 
<dd>Number of entries in a receive queue's descriptor ring. The default value is 1024. Different interfaces can be assigned different values via the dev.&lt;port&gt;.X.qsize_rxq sysctl. This sysctl works only when the interface has never been marked up (as done by ifconfig up).</dd> 
<dt><var>hw.cxgbe.interrupt_types</var></dt> 
<dd>Permitted interrupt types. Bit 0 represents INTx (line interrupts), bit 1 MSI, and bit 2 MSI-X. The default is 7 (all allowed). The driver selects the best possible type out of the allowed types. Note that Virtual Functions do not support INTx interrupts and fail to attach if neither MSI nor MSI-X are enabled.</dd> 
<dt><var>hw.cxgbe.fl_pktshift</var></dt> 
<dd>Number of padding bytes inserted before the beginning of an Ethernet frame in the receive buffer. The default value of 2 ensures that the Ethernet payload (usually the IP header) is at a 4 byte aligned address. 0-7 are all valid values.</dd> 
<dt><var>hw.cxgbe.fl_pad</var></dt> 
<dd>A non-zero value ensures that writes from the hardware to a receive buffer are padded up to the specified boundary. The default is -1 which lets the driver pick a pad boundary. 0 disables trailer padding completely.</dd> 
<dt><var>hw.cxgbe.buffer_packing</var></dt> 
<dd>Allow the hardware to deliver multiple frames in the same receive buffer opportunistically. The default is -1 which lets the driver decide. 0 or 1 explicitly disable or enable this feature.</dd> 
<dt><var>hw.cxgbe.allow_mbufs_in_cluster</var></dt> 
<dd>1 allows the driver to lay down one or more mbufs within the receive buffer opportunistically. This is the default. 0 prohibits the driver from doing so.</dd> 
<dt><var>hw.cxgbe.largest_rx_cluster</var></dt> <dd style="width: auto;"> </dd> 
<dt><var>hw.cxgbe.safest_rx_cluster</var></dt> 
<dd>Sizes of rx clusters. Each of these must be set to one of the sizes available (usually 2048, 4096, 9216, and 16384) and largest_rx_cluster must be greater than or equal to safest_rx_cluster. The defaults are 16384 and 4096 respectively. The driver never attempts to allocate a receive buffer larger than largest_rx_cluster and falls back to allocating buffers of safest_rx_cluster size if an allocation larger than safest_rx_cluster fails. Note that largest_rx_cluster merely establishes a ceiling -- the driver is allowed to allocate buffers of smaller sizes.</dd>
</dl>
<p>Certain settings and resources for Virtual Functions are dictated by the parent Physical Function driver. For example, the Physical Function driver limits the number of queues available to a Virtual Function. Some of these limits can be adjusted in the firmware configuration file used with the Physical Function driver.</p>
<p>The PAUSE settings on the port of a Virtual Function are inherited from the settings of the same port on the Physical Function. Virtual Functions cannot modify the setting and track changes made to the associated port's setting by the Physical Function driver.</p>
<p>Receive queues on a Virtual Function always drop packets in response to congestion (equivalent to setting <var>hw.cxgbe.cong_drop</var> to 1).</p>
<p>The VF driver currently depends on the PF driver. As a result, loading the VF driver also loads the PF driver as a dependency.</p> <h2>SUPPORT</h2>
<p>For general information and support, go to the Chelsio support website at: http://www.chelsio.com/.</p>
<p>If an issue is identified with this driver with a supported adapter, email all the specific information related to the issue to &lt;<a href="mailto:support@chelsio.com">support@chelsio.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>altq(4), arp(4), cxgbe(4), netintro(4), ng_ether(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>cxgbev</code> device driver first appeared in FreeBSD 11.1 and FreeBSD 11.1.</p> <h2>AUTHORS</h2>
<p>The <code>cxgbev</code> driver was written by Navdeep Parhar &lt;<a href="mailto:np@FreeBSD.org">np@FreeBSD.org</a>&gt; and John Baldwin &lt;<a href="mailto:jhb@FreeBSD.org">jhb@FreeBSD.org</a>&gt;.</p>
