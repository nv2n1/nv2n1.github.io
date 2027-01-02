---
title: "rte_pcapng_add_interface(3)"
name: "rte_pcapng_add_interface"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pcapng_add_interface/"
description: "rte_pcapng.h"
---

<p>rte_pcapng.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;rte_mempool.h&gt;</code></pre><h3>Enumerations</h3><p>enum rte_pcapng_direction</p><h3>Functions</h3><pre><code>rte_pcapng_t * rte_pcapng_fdopen (int fd, const char *osname, const char *hardware, const char *appname, const char *comment)
void rte_pcapng_close (rte_pcapng_t *self)
int rte_pcapng_add_interface (rte_pcapng_t *self, uint16_t port, uint16_t link_type, const char *ifname, const char *ifdescr, const char *filter)
struct rte_mbuf * rte_pcapng_copy (uint16_t port_id, uint32_t queue, const struct rte_mbuf *m, struct rte_mempool *mp, uint32_t length, enum rte_pcapng_direction direction, const char *comment)
uint32_t rte_pcapng_mbuf_size (uint32_t length)
ssize_t rte_pcapng_write_packets (rte_pcapng_t *self, struct rte_mbuf *pkts[], uint16_t nb_pkts)
ssize_t rte_pcapng_write_stats (rte_pcapng_t *self, uint16_t port, uint64_t ifrecv, uint64_t ifdrop, const char *comment)</code></pre><h2>Detailed Description</h2>
<p>RTE pcapng</p>

<p>Pcapng is an evolution from the pcap format, created to address some of its deficiencies. Namely, the lack of extensibility and inability to store additional information.</p>

<p>For details about the file format see RFC: https://www.ietf.org/id/draft-tuexen-opsawg-pcapng-03.html and https://github.com/pcapng/pcapng/</p>
<p>Definition in file <b>rte_pcapng.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_pcapng_direction</b></h3>
<p>Direction flag These should match Enhanced Packet Block flag bits</p>
<p>Definition at line <b>105</b> of file <b>rte_pcapng.h</b>.</p> <h2>Function Documentation</h2> <h3>rte_pcapng_t * rte_pcapng_fdopen (int fd, const char * osname, const char * hardware, const char * appname, const char * comment)</h3>
<p>Write data to existing open file</p>

<p><b>Parameters</b></p>
<p><i>fd</i> file descriptor
<br/>
<i>osname</i> Optional description of the operating system. Examples: &quot;Debian 11&quot;, &quot;Windows Server 22&quot;
<br/>
<i>hardware</i> Optional description of the hardware used to create this file. Examples: &quot;x86 Virtual Machine&quot;
<br/>
<i>appname</i> Optional: application name recorded in the pcapng file. Example: &quot;dpdk-dumpcap 1.0 (DPDK 20.11)&quot;
<br/>
<i>comment</i> Optional comment to add to file header.</p>
<p><b>Returns</b></p>
<p>handle to library, or NULL in case of error (and rte_errno is set).</p> <h3>void rte_pcapng_close (rte_pcapng_t * self)</h3>
<p>Close capture file</p>

<p><b>Parameters</b></p>
<p><i>self</i> handle to library</p> <h3>int rte_pcapng_add_interface (rte_pcapng_t * self, uint16_t port, uint16_t link_type, const char * ifname, const char * ifdescr, const char * filter)</h3>
<p>Add interface information to the capture file</p>

<p><b>Parameters</b></p>
<p><i>self</i> The handle to the packet capture file
<br/>
<i>port</i> The Ethernet port to report stats on.
<br/>
<i>link_type</i> The link type (e.g., DLT_EN10MB).
<br/>
<i>ifname</i> (optional) Interface name to record in the file. If not specified, name will be constructed from port
<br/>
<i>ifdescr</i> (optional) Interface description to record in the file.
<br/>
<i>filter</i> Capture filter to record in the file.</p>
<p>Interfaces must be added to the output file after opening and before any packet record. All ports used in packet capture must be added.</p>

<p><b>Returns</b></p>
<p>number of bytes written to file, -1 on failure</p> <h3>struct <b>rte_mbuf</b> * rte_pcapng_copy (uint16_t port_id, uint32_t queue, const struct <b>rte_mbuf</b> * m, struct <b>rte_mempool</b> * mp, uint32_t length, enum <b>rte_pcapng_direction</b> direction, const char * comment)</h3>
<p>Format an mbuf for writing to file.</p>

<p><b>Parameters</b></p>
<p><i>port_id</i> The Ethernet port on which packet was received or is going to be transmitted.
<br/>
<i>queue</i> The queue on the Ethernet port where packet was received or is going to be transmitted.
<br/>
<i>mp</i> The mempool from which the &quot;clone&quot; mbufs are allocated.
<br/>
<i>m</i> The mbuf to copy
<br/>
<i>length</i> The upper limit on bytes to copy. Passing UINT32_MAX means all data (after offset).
<br/>
<i>direction</i> The direction of the packer: receive, transmit or unknown.
<br/>
<i>comment</i> Packet comment.</p>
<p><b>Returns</b></p> <ul> <li>The pointer to the new mbuf formatted for pcapng_write</li> <li>NULL on error such as invalid port or out of memory.</li>
</ul> <h3>uint32_t rte_pcapng_mbuf_size (uint32_t length)</h3>
<p>Determine optimum mbuf data size.</p>

<p><b>Parameters</b></p>
<p><i>length</i> The largest packet that will be copied.</p>
<p><b>Returns</b></p>
<p>The minimum size of mbuf data to handle packet with length bytes. Accounting for required header and trailer fields</p> <h3>ssize_t rte_pcapng_write_packets (rte_pcapng_t * self, struct <b>rte_mbuf</b> * pkts[], uint16_t nb_pkts)</h3>
<p>Write packets to the capture file.</p>

<p>Packets to be captured are copied by <b>rte_pcapng_copy()</b> and then this function is called to write them to the file.</p>

<p><b>Warning</b></p>
<p>Do not pass original mbufs from transmit or receive or file will be invalid pcapng format.</p>
<p><b>Parameters</b></p>
<p><i>self</i> The handle to the packet capture file
<br/>
<i>pkts</i> The address of an array of <i>nb_pkts</i> pointers to <i></i><b>rte_mbuf</b><i></i><b> structures which contain the output packets</b>
<br/>
<i>nb_pkts</i> The number of packets to write to the file.</p>
<p><b>Returns</b></p>
<p>The number of bytes written to file, -1 on failure to write file. The mbuf's in <i>pkts</i> are always freed.</p> <h3>ssize_t rte_pcapng_write_stats (rte_pcapng_t * self, uint16_t port, uint64_t ifrecv, uint64_t ifdrop, const char * comment)</h3>
<p>Write an Interface statistics block. For statistics, use 0 if don't know or care to report it. Should be called before closing capture to report results.</p>

<p><b>Parameters</b></p>
<p><i>self</i> The handle to the packet capture file
<br/>
<i>port</i> The Ethernet port to report stats on.
<br/>
<i>ifrecv</i> The number of packets received by capture. Optional: use UINT64_MAX if not known.
<br/>
<i>ifdrop</i> The number of packets missed by the capture process. Optional: use UINT64_MAX if not known.
<br/>
<i>comment</i> Optional comment to add to statistics.</p>
<p><b>Returns</b></p>
<p>On success number of bytes written to file, -1 on failure to write file (and errno is set)</p><ul> <li>(-EINVAL) if bad parameter.</li> <li>(-ENOMEM) if unable to allocate resources.</li>
</ul> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
