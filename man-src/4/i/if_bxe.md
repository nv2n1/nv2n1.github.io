---
title: "if_bxe(4)"
name: "if_bxe"
section: "4"
letter: "i"
url: "/docs/linux/man/4-if_bxe/"
description: "bxe – QLogic NetXtreme II Ethernet 10Gb PCIe adapter driver"
---

<p><code>bxe</code> – QLogic NetXtreme II Ethernet 10Gb PCIe adapter driver</p> <h2>SYNOPSIS</h2>
<p>To compile this driver into the kernel, place the following lines in your kernel configuration file:</p><p>device bxe</p><p>Alternatively, to load the driver as a module at boot time, place the following line in <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5):</p><pre><code>if_bxe_load="YES"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>bxe</code> driver provides support for PCIe 10Gb Ethernet adapters based on the QLogic NetXtreme II family of 10Gb chips. The driver supports Jumbo Frames, VLAN tagging, checksum offload (IPv4, TCP, UDP, IPv6-TCP, IPv6-UDP), MSI-X interrupts, TCP Segmentation Offload (TSO), Large Receive Offload (LRO), and Receive Side Scaling (RSS).</p> <h2>HARDWARE</h2>
<p>The <code>bxe</code> driver provides support for various NICs based on the QLogic NetXtreme II family of 10Gb Ethernet controller chips, including the following:</p>

<ul> <li>QLogic NetXtreme II BCM57710 10Gb</li> <li>QLogic NetXtreme II BCM57711 10Gb</li> <li>QLogic NetXtreme II BCM57711E 10Gb</li> <li>QLogic NetXtreme II BCM57712 10Gb</li> <li>QLogic NetXtreme II BCM57712-MF 10Gb</li> <li>QLogic NetXtreme II BCM57800 10Gb</li> <li>QLogic NetXtreme II BCM57800-MF 10Gb</li> <li>QLogic NetXtreme II BCM57810 10Gb</li> <li>QLogic NetXtreme II BCM57810-MF 10Gb</li> <li>QLogic NetXtreme II BCM57840 10Gb / 20Gb</li> <li>QLogic NetXtreme II BCM57840-MF 10Gb</li>
</ul> <h2>CONFIGURATION</h2>
<p>There a number of configuration parameters that can be set to tweak the driver's behavior. These parameters can be set via the <a href="/docs/linux/man/5-loader-conf/">loader.conf</a>(5) file to take affect during the next system boot. The following parameters affect ALL instances of the driver.</p>
<dl> 
<dt><var>hw.bxe.debug</var></dt> 
<dd>DEFAULT = 0 <br/> Sets the default logging level of the driver. See the Diagnostics and Debugging section below for more details.</dd> 
<dt><var>hw.bxe.interrupt_mode</var></dt> 
<dd>DEFAULT = 2 <br/> Sets the default interrupt mode: 0=IRQ, 1=MSI, 2=MSIX. If set to MSIX and allocation fails, the driver will roll back and attempt MSI allocation. If MSI allocation fails, the driver will roll back and attempt fixed level IRQ allocation. If IRQ allocation fails, then the driver load fails. With MSI/MSIX, the driver attempts to allocate a vector for each queue in addition to one more for default processing.</dd> 
<dt><var>hw.bxe.queue_count</var></dt> 
<dd>DEFAULT = 4 <br/> Sets the default number of fast path packet processing queues. Note that one MSI/MSIX interrupt vector is allocated per-queue.</dd> 
<dt><var>hw.bxe.max_rx_bufs</var></dt> 
<dd>DEFAULT = 0 <br/> Sets the maximum number of receive buffers to allocate per-queue. Zero(0) means to allocate a receive buffer for every buffer descriptor. By default this equates to 4080 buffers per-queue which is the maximum value for this config parameter.</dd> 
<dt><var>hw.bxe.hc_rx_ticks</var></dt> 
<dd>DEFAULT = 25 <br/> Sets the number of ticks for host interrupt coalescing in the receive path.</dd> 
<dt><var>hw.bxe.hc_tx_ticks</var></dt> 
<dd>DEFAULT = 50 <br/> Sets the number of ticks for host interrupt coalescing in the transmit path.</dd> 
<dt><var>hw.bxe.rx_budget</var></dt> 
<dd>DEFAULT = 0xffffffff <br/> Sets the maximum number of receive packets to process in an interrupt. If the budget is reached then the remaining/pending packets will be processed in a scheduled taskqueue.</dd> 
<dt><var>hw.bxe.max_aggregation_size</var></dt> 
<dd>DEFAULT = 32768 <br/> Sets the maximum LRO aggregration byte size. The higher the value the more packets the hardware will aggregate. Maximum is 65K.</dd> 
<dt><var>hw.bxe.mrrs</var></dt> 
<dd>DEFAULT = -1 <br/> Sets the PCI MRRS: -1=Auto, 0=128B, 1=256B, 2=512B, 3=1KB</dd> 
<dt><var>hw.bxe.autogreeen</var></dt> 
<dd>DEFAULT = 0 <br/> Set AutoGrEEEN: 0=HW_DEFAULT, 1=FORCE_ON, 2=FORCE_OFF</dd> 
<dt><var>hw.bxe.udp_rss</var></dt> 
<dd>DEFAULT = 0 <br/> Enable/Disable 4-tuple RSS for UDP: 0=DISABLED, 1=ENABLED</dd>
</dl>
<p>Special care must be taken when modifying the number of queues and receive buffers. FreeBSD imposes a limit on the maximum number of mbuf(9) allocations. If buffer allocations fail, the interface initialization will fail and the interface will not be usable. The driver does not make a best effort for buffer allocations. It is an all or nothing effort.</p>
<p>You can tweak the mbuf(9) allocation limit using <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8) and view the current usage with netstat(1) as follows:</p> <pre># netstat -m
# sysctl kern.ipc.nmbclusters
# sysctl kern.ipc.nmbclusters=&lt;#&gt;</pre> <p>There are additional configuration parameters that can be set on a per-instance basis to dynamically override the default configuration. The '#' below must be replaced with the driver instance / interface unit number:</p>
<dl> 
<dt><var>dev.bxe.#.debug</var></dt> 
<dd>DEFAULT = 0 <br/> Sets the default logging level of the driver instance. See <var>hw.bxe.debug</var> above and the Diagnostics and Debugging section below for more details.</dd> 
<dt><var>dev.bxe.#.rx_budget</var></dt> 
<dd>DEFAULT = 0xffffffff <br/> Sets the maximum number of receive packets to process in an interrupt for the driver instance. See <var>hw.bxe.rx_budget</var> above for more details.</dd>
</dl>
<p>Additional items can be configured using <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8):</p>
<dl> 
<dt><var>MTU - Maximum Transmission Unit</var></dt> 
<dd>DEFAULT = 1500 <br/> RANGE = 46-9184 <br/> # ifconfig bxe# mtu &lt;n&gt;</dd> 
<dt><var>Promiscuous Mode</var></dt> 
<dd>DEFAULT = OFF <br/> # ifconfig bxe# [ promisc | -promisc ]</dd> 
<dt><var>Rx/Tx Checksum Offload</var></dt> 
<dd>DEFAULT = RX/TX CSUM ON <br/> Note that the Rx and Tx settings are not independent. <br/> # ifconfig bxe# [ rxcsum | -rxcsum | txcsum | -txcsum ]</dd> 
<dt><var>TSO - TCP Segmentation Offload</var></dt> 
<dd>DEFAULT = ON <br/> # ifconfig bxe# [ tso | -tso | tso6 | -tso6 ]</dd> 
<dt><var>LRO - TCP Large Receive Offload</var></dt> 
<dd>DEFAULT = ON <br/> # ifconfig bxe# [ lro | -lro ]</dd>
</dl> <h2>DIAGNOSTICS AND DEBUGGING</h2>
<p>There are many statistics exposed by <code>bxe</code> via <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8).</p>
<p>To dump the default driver configuration:</p> <pre># sysctl -a | grep hw.bxe</pre> <p>To dump every instance's configuration and detailed statistics:</p> <pre># sysctl -a | grep dev.bxe</pre> <p>To dump information for a single instance (replace the '#' with the driver instance / interface unit number):</p> <pre># sysctl -a | grep dev.bxe.#</pre> <p>To dump information for all the queues of a single instance:</p> <pre># sysctl -a | grep dev.bxe.#.queue</pre> <p>To dump information for a single queue of a single instance (replace the additional '#' with the queue number):</p> <pre># sysctl -a | grep dev.bxe.#.queue.#</pre> <p>The <code>bxe</code> driver has the ability to dump a ton of debug messages to the system log. The default level of logging can be set with the <var>hw.bxe.debug</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). Take care with this setting as it can result in too many logs being dumped. Since this parameter is the default one, it affects every instance and will dramatically change the timing in the driver. A better alternative to aid in debugging is to dynamically change the debug level of a specific instance with the <var>dev.bxe.#.debug</var> <a href="/docs/linux/man/8-sysctl/">sysctl</a>(8). This allows you to turn on/off logging of various debug groups on-the-fly.</p>
<p>The different debug groups that can be toggled are:</p> <pre>DBG_LOAD   0x00000001 /* load and unload    */
DBG_INTR   0x00000002 /* interrupt handling */
DBG_SP     0x00000004 /* slowpath handling  */
DBG_STATS  0x00000008 /* stats updates      */
DBG_TX     0x00000010 /* packet transmit    */
DBG_RX     0x00000020 /* packet receive     */
DBG_PHY    0x00000040 /* phy/link handling  */
DBG_IOCTL  0x00000080 /* ioctl handling     */
DBG_MBUF   0x00000100 /* dumping mbuf info  */
DBG_REGS   0x00000200 /* register access    */
DBG_LRO    0x00000400 /* lro processing     */
DBG_ASSERT 0x80000000 /* debug assert       */
DBG_ALL    0xFFFFFFFF /* flying monkeys     */</pre> <p>For example, to debug an issue in the receive path on bxe0:</p> <pre># sysctl dev.bxe.0.debug=0x22</pre> <p>When finished turn the logging back off:</p> <pre># sysctl dev.bxe.0.debug=0</pre> <h2>SUPPORT</h2>
<p>For support questions please contact your QLogic approved reseller or QLogic Technical Support at http://support.qlogic.com, or by E-mail at &lt;<a href="mailto:support@qlogic.com">support@qlogic.com</a>&gt;.</p> <h2>SEE ALSO</h2>
<p>netstat(1), altq(4), arp(4), netintro(4), ng_ether(4), vlan(4), <a href="/docs/linux/man/8-ifconfig/">ifconfig</a>(8)</p> <h2>HISTORY</h2>
<p>The <code>bxe</code> device driver first appeared in FreeBSD 9.0.</p> <h2>AUTHORS</h2>
<p>The <code>bxe</code> driver was written by Eric Davis &lt;<a href="mailto:edavis@broadcom.com">edavis@broadcom.com</a>&gt;, <br/> David Christensen &lt;<a href="mailto:davidch@broadcom.com">davidch@broadcom.com</a>&gt;, and <br/> Gary Zambrano &lt;<a href="mailto:zambrano@broadcom.com">zambrano@broadcom.com</a>&gt;.</p>
