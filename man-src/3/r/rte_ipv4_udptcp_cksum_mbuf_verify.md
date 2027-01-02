---
title: "rte_ipv4_udptcp_cksum_mbuf_verify(3)"
name: "rte_ipv4_udptcp_cksum_mbuf_verify"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipv4_udptcp_cksum_mbuf_verify/"
description: "rte_ip4.h"
---

<p>rte_ip4.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;arpa/inet.h&gt;
#include &lt;netinet/ip.h&gt;
#include &lt;netinet/ip6.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_cksum.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_IPV4(a, b, c, d)
#define RTE_IPV4_MAX_PKT_LEN 65535
#define RTE_IPV4_HDR_IHL_MASK (0x0f)
#define RTE_IPV4_IHL_MULTIPLIER (4)
#define RTE_IPV4_ANY ((uint32_t)0x00000000)
#define RTE_IPV4_LOOPBACK ((uint32_t)0x7f000001)
#define RTE_IPV4_BROADCAST ((uint32_t)0xe0000000)
#define RTE_IPV4_ALLHOSTS_GROUP ((uint32_t)0xe0000001)
#define RTE_IPV4_ALLRTRS_GROUP ((uint32_t)0xe0000002)
#define RTE_IPV4_MAX_LOCAL_GROUP ((uint32_t)0xe00000ff)
#define RTE_IPV4_MIN_MCAST RTE_IPV4(224, 0, 0, 0)
#define RTE_IPV4_MAX_MCAST RTE_IPV4(239, 255, 255, 255)
#define RTE_IS_IPV4_MCAST(x)</code></pre><h3>Functions</h3><pre><code>struct __rte_aligned (2) __rte_packed_begin rte_ipv4_hdr
static uint8_t rte_ipv4_hdr_len (const struct rte_ipv4_hdr *ipv4_hdr)
static uint16_t rte_ipv4_cksum (const struct rte_ipv4_hdr *ipv4_hdr)
static __rte_experimental uint16_t rte_ipv4_cksum_simple (const struct rte_ipv4_hdr *ipv4_hdr)
static uint16_t rte_ipv4_phdr_cksum (const struct rte_ipv4_hdr *ipv4_hdr, uint64_t ol_flags)
static uint16_t rte_ipv4_udptcp_cksum (const struct rte_ipv4_hdr *ipv4_hdr, const void *l4_hdr)
static uint16_t rte_ipv4_udptcp_cksum_mbuf (const struct rte_mbuf *m, const struct rte_ipv4_hdr *ipv4_hdr, uint16_t l4_off)
static int rte_ipv4_udptcp_cksum_verify (const struct rte_ipv4_hdr *ipv4_hdr, const void *l4_hdr)
static int rte_ipv4_udptcp_cksum_mbuf_verify (const struct rte_mbuf *m, const struct rte_ipv4_hdr *ipv4_hdr, uint16_t l4_off)</code></pre><h2>Detailed Description</h2>
<p>IPv4-related defines</p>
<p>Definition in file <b>rte_ip4.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_IPV4( a, b, c, d)</h3>
<p><b>Value:</b></p>
<pre>    (((uint32_t)((a) &amp; 0xff) &lt;&lt; 24) | ((uint32_t)((b) &amp; 0xff) &lt;&lt; 16) | \
    ((uint32_t)((c) &amp; 0xff) &lt;&lt; 8) | ((uint32_t)((d) &amp; 0xff)))</pre>

<p>Create IPv4 address</p>
<p>Definition at line <b>68</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_MAX_PKT_LEN 65535</h3>
<p>Maximal IPv4 packet length (including a header)</p>
<p>Definition at line <b>72</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_HDR_IHL_MASK (0x0f)</h3>
<p>Internet header length mask for version_ihl field</p>
<p>Definition at line <b>75</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_IHL_MULTIPLIER (4)</h3>
<p>Internet header length field multiplier (IHL field specifies overall header length in number of 4-byte words)</p>
<p>Definition at line <b>80</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_ANY ((uint32_t)0x00000000)</h3>
<p>0.0.0.0</p>
<p>Definition at line <b>108</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_LOOPBACK ((uint32_t)0x7f000001)</h3>
<p>127.0.0.1</p>
<p>Definition at line <b>109</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_BROADCAST ((uint32_t)0xe0000000)</h3>
<p>224.0.0.0</p>
<p>Definition at line <b>110</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_ALLHOSTS_GROUP ((uint32_t)0xe0000001)</h3>
<p>224.0.0.1</p>
<p>Definition at line <b>111</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_ALLRTRS_GROUP ((uint32_t)0xe0000002)</h3>
<p>224.0.0.2</p>
<p>Definition at line <b>112</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_MAX_LOCAL_GROUP ((uint32_t)0xe00000ff)</h3>
<p>224.0.0.255</p>
<p>Definition at line <b>113</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_MIN_MCAST <b>RTE_IPV4</b>(224, 0, 0, 0)</h3>
<p>Minimal IPv4-multicast address</p>
<p>Definition at line <b>118</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IPV4_MAX_MCAST <b>RTE_IPV4</b>(239, 255, 255, 255)</h3>
<p>Maximum IPv4 multicast address</p>
<p>Definition at line <b>120</b> of file <b>rte_ip4.h</b>.</p> <h3>#define RTE_IS_IPV4_MCAST( x)</h3>
<p><b>Value:</b></p>
<pre>    ((x) &gt;= RTE_IPV4_MIN_MCAST &amp;&amp; (x) &lt;= RTE_IPV4_MAX_MCAST)</pre>

<p>check if IPv4 address is multicast</p>
<p>Definition at line <b>123</b> of file <b>rte_ip4.h</b>.</p> <h2>Function Documentation</h2> <h3>struct __rte_aligned (2 )</h3>
<p>IPv4 Header &lt; version and header length</p>

<p>&lt; header length</p>

<p>&lt; version</p>

<p>&lt; type of service</p>

<p>&lt; length of packet</p>

<p>&lt; packet ID</p>

<p>&lt; fragmentation offset</p>

<p>&lt; time to live</p>

<p>&lt; protocol ID</p>

<p>&lt; header checksum</p>

<p>&lt; source address</p>

<p>&lt; destination address</p>
<p>Definition at line <b>1</b> of file <b>rte_ip4.h</b>.</p> <h3>uint8_t rte_ipv4_hdr_len (const struct rte_ipv4_hdr * ipv4_hdr) [inline], [static]</h3>
<p>Get the length of an IPv4 header.</p>

<p><b>Parameters</b></p>
<p><i>ipv4_hdr</i> Pointer to the IPv4 header.</p>
<p><b>Returns</b></p>
<p>The length of the IPv4 header (with options if present) in bytes.</p>
<p>Definition at line <b>140</b> of file <b>rte_ip4.h</b>.</p> <h3>uint16_t rte_ipv4_cksum (const struct rte_ipv4_hdr * ipv4_hdr) [inline], [static]</h3>
<p>Process the IPv4 checksum of an IPv4 header.</p>

<p>The checksum field must be set to 0 by the caller.</p>

<p><b>Parameters</b></p>
<p><i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.</p>
<p><b>Returns</b></p>
<p>The complemented checksum to set in the IP packet.</p>
<p>Definition at line <b>157</b> of file <b>rte_ip4.h</b>.</p> <h3>__rte_experimental uint16_t rte_ipv4_cksum_simple (const struct rte_ipv4_hdr * ipv4_hdr) [inline], [static]</h3>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this API may change without prior notice.</p>
<p>Process the IPv4 checksum of an IPv4 header without any extensions.</p>

<p>The checksum field does NOT have to be set by the caller, the field is skipped by the calculation.</p>

<p><b>Parameters</b></p>
<p><i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.</p>
<p><b>Returns</b></p>
<p>The complemented checksum to set in the IP packet.</p>
<p>Definition at line <b>180</b> of file <b>rte_ip4.h</b>.</p> <h3>uint16_t rte_ipv4_phdr_cksum (const struct rte_ipv4_hdr * ipv4_hdr, uint64_t ol_flags) [inline], [static]</h3>
<p>Process the pseudo-header checksum of an IPv4 header.</p>

<p>The checksum field must be set to 0 by the caller.</p>

<p>Depending on the ol_flags, the pseudo-header checksum expected by the drivers is not the same. For instance, when TSO is enabled, the IP payload length must not be included in the packet.</p>

<p>When ol_flags is 0, it computes the standard pseudo-header checksum.</p>

<p><b>Parameters</b></p>
<p><i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.
<br/>
<i>ol_flags</i> The ol_flags of the associated mbuf.</p>
<p><b>Returns</b></p>
<p>The non-complemented checksum to set in the L4 header.</p>
<p>Definition at line <b>218</b> of file <b>rte_ip4.h</b>.</p> <h3>uint16_t rte_ipv4_udptcp_cksum (const struct rte_ipv4_hdr * ipv4_hdr, const void * l4_hdr) [inline], [static]</h3>
<p>Process the IPv4 UDP or TCP checksum.</p>

<p>The layer 4 checksum must be set to 0 in the L4 header by the caller.</p>

<p><b>Parameters</b></p>
<p><i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.
<br/>
<i>l4_hdr</i> The pointer to the beginning of the L4 header.</p>
<p><b>Returns</b></p>
<p>The complemented checksum to set in the L4 header.</p>
<p>Definition at line <b>282</b> of file <b>rte_ip4.h</b>.</p> <h3>uint16_t rte_ipv4_udptcp_cksum_mbuf (const struct <b>rte_mbuf</b> * m, const struct rte_ipv4_hdr * ipv4_hdr, uint16_t l4_off) [inline], [static]</h3>
<p>Compute the IPv4 UDP/TCP checksum of a packet.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.
<br/>
<i>l4_off</i> The offset in bytes to start L4 checksum.</p>
<p><b>Returns</b></p>
<p>The complemented checksum to set in the L4 header.</p>
<p>Definition at line <b>339</b> of file <b>rte_ip4.h</b>.</p> <h3>int rte_ipv4_udptcp_cksum_verify (const struct rte_ipv4_hdr * ipv4_hdr, const void * l4_hdr) [inline], [static]</h3>
<p>Validate the IPv4 UDP or TCP checksum.</p>

<p>In case of UDP, the caller must first check if udp_hdr-&gt;dgram_cksum is 0 (i.e. no checksum).</p>

<p><b>Parameters</b></p>
<p><i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.
<br/>
<i>l4_hdr</i> The pointer to the beginning of the L4 header.</p>
<p><b>Returns</b></p>
<p>Return 0 if the checksum is correct, else -1.</p>
<p>Definition at line <b>371</b> of file <b>rte_ip4.h</b>.</p> <h3>int rte_ipv4_udptcp_cksum_mbuf_verify (const struct <b>rte_mbuf</b> * m, const struct rte_ipv4_hdr * ipv4_hdr, uint16_t l4_off) [inline], [static]</h3>
<p>Verify the IPv4 UDP/TCP checksum of a packet.</p>

<p>In case of UDP, the caller must first check if udp_hdr-&gt;dgram_cksum is 0 (i.e. no checksum).</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>ipv4_hdr</i> The pointer to the contiguous IPv4 header.
<br/>
<i>l4_off</i> The offset in bytes to start L4 checksum.</p>
<p><b>Returns</b></p>
<p>Return 0 if the checksum is correct, else -1.</p>
<p>Definition at line <b>398</b> of file <b>rte_ip4.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
