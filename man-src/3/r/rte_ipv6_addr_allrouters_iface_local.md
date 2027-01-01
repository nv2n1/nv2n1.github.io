---
title: "RTE_IPV6_ADDR_ALLROUTERS_IFACE_LOCAL(3)"
name: "rte_ipv6_addr_allrouters_iface_local"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipv6_addr_allrouters_iface_local/"
description: "rte_ip6.h"
---

<p>rte_ip6.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;
#include &lt;string.h&gt;
#include &lt;sys/socket.h&gt;
#include &lt;sys/types.h&gt;
#include &lt;netinet/in.h&gt;
#include &lt;arpa/inet.h&gt;
#include &lt;netinet/ip6.h&gt;
#include &lt;rte_byteorder.h&gt;
#include &lt;rte_cksum.h&gt;
#include &lt;rte_ether.h&gt;
#include &lt;rte_mbuf.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ipv6_addr</p><h3>Macros</h3><pre><code>#define RTE_IPV6_ADDR_SIZE 16
#define RTE_IPV6_MAX_DEPTH (RTE_IPV6_ADDR_SIZE * CHAR_BIT)
#define RTE_IPV6_U16_SPLIT(x)
#define RTE_IPV6(a, b, c, d, e, f, g, h)
#define RTE_IPV6_ADDR_FMT '%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x'
#define RTE_IPV6_ADDR_SPLIT(ip)
#define RTE_IPV6_MASK_FULL RTE_IPV6(0xffff, 0xffff, 0xffff, 0xffff, 0xffff, 0xffff, 0xffff, 0xffff)
#define RTE_IPV6_ADDR_UNSPEC RTE_IPV6(0, 0, 0, 0, 0, 0, 0, 0)
#define RTE_IPV6_ADDR_LOOPBACK RTE_IPV6(0, 0, 0, 0, 0, 0, 0, 1)
#define RTE_IPV6_MIN_MTU 1280
#define RTE_IPV6_EHDR_MF_SHIFT 0</code></pre><p>Well known multicast addresses</p><pre><code>#define RTE_IPV6_ADDR_ALLNODES_IFACE_LOCAL RTE_IPV6(0xff01, 0, 0, 0, 0, 0, 0, 1)
#define RTE_IPV6_ADDR_ALLNODES_LINK_LOCAL RTE_IPV6(0xff02, 0, 0, 0, 0, 0, 0, 1)
#define RTE_IPV6_ADDR_ALLROUTERS_IFACE_LOCAL RTE_IPV6(0xff01, 0, 0, 0, 0, 0, 0, 2)
#define RTE_IPV6_ADDR_ALLROUTERS_LINK_LOCAL RTE_IPV6(0xff02, 0, 0, 0, 0, 0, 0, 2)
#define RTE_IPV6_ADDR_ALLROUTERS_SITE_LOCAL RTE_IPV6(0xff05, 0, 0, 0, 0, 0, 0, 2)</code></pre><h3>Enumerations</h3><p>enum rte_ipv6_mc_scope { RTE_IPV6_MC_SCOPE_NONE = 0x00, RTE_IPV6_MC_SCOPE_IFACELOCAL = 0x01, RTE_IPV6_MC_SCOPE_LINKLOCAL = 0x02, RTE_IPV6_MC_SCOPE_SITELOCAL = 0x05, RTE_IPV6_MC_SCOPE_ORGLOCAL = 0x08, RTE_IPV6_MC_SCOPE_GLOBAL = 0x0e }</p><h3>Functions</h3><pre><code>static bool rte_ipv6_addr_eq (const struct rte_ipv6_addr *a, const struct rte_ipv6_addr *b)
static void rte_ipv6_addr_mask (struct rte_ipv6_addr *ip, uint8_t depth)
static bool rte_ipv6_addr_eq_prefix (const struct rte_ipv6_addr *a, const struct rte_ipv6_addr *b, uint8_t depth)
static uint8_t rte_ipv6_mask_depth (const struct rte_ipv6_addr *mask)
static bool rte_ipv6_addr_is_unspec (const struct rte_ipv6_addr *ip)
static bool rte_ipv6_addr_is_loopback (const struct rte_ipv6_addr *ip)
static bool rte_ipv6_addr_is_linklocal (const struct rte_ipv6_addr *ip)
static bool rte_ipv6_addr_is_sitelocal (const struct rte_ipv6_addr *ip)
static bool rte_ipv6_addr_is_v4compat (const struct rte_ipv6_addr *ip)
static bool rte_ipv6_addr_is_v4mapped (const struct rte_ipv6_addr *ip)
static bool rte_ipv6_addr_is_mcast (const struct rte_ipv6_addr *ip)
static enum rte_ipv6_mc_scope rte_ipv6_mc_scope (const struct rte_ipv6_addr *ip)
static void rte_ipv6_solnode_from_addr (struct rte_ipv6_addr *sol, const struct rte_ipv6_addr *ip)
static void rte_ether_mcast_from_ipv6 (struct rte_ether_addr *mac, const struct rte_ipv6_addr *ip)
struct __rte_aligned (2) __rte_packed_begin rte_ipv6_hdr
static int rte_ipv6_check_version (const struct rte_ipv6_hdr *ip)
static uint16_t rte_ipv6_phdr_cksum (const struct rte_ipv6_hdr *ipv6_hdr, uint64_t ol_flags)
static uint16_t rte_ipv6_udptcp_cksum (const struct rte_ipv6_hdr *ipv6_hdr, const void *l4_hdr)
static uint16_t rte_ipv6_udptcp_cksum_mbuf (const struct rte_mbuf *m, const struct rte_ipv6_hdr *ipv6_hdr, uint16_t l4_off)
static int rte_ipv6_udptcp_cksum_verify (const struct rte_ipv6_hdr *ipv6_hdr, const void *l4_hdr)
static int rte_ipv6_udptcp_cksum_mbuf_verify (const struct rte_mbuf *m, const struct rte_ipv6_hdr *ipv6_hdr, uint16_t l4_off)
static int rte_ipv6_get_next_ext (const uint8_t *p, int proto, size_t *ext_len)</code></pre><h2>Detailed Description</h2>
<p>IPv6-related defines</p>
<p>Definition in file <b>rte_ip6.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_IPV6_ADDR_SIZE 16</h3>
<p>Maximum IPv6 address size in bytes.</p>
<p>Definition at line <b>43</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_MAX_DEPTH (<b>RTE_IPV6_ADDR_SIZE</b> * CHAR_BIT)</h3>
<p>Maximum IPv6 address size in bits.</p>
<p>Definition at line <b>48</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_U16_SPLIT( x)</h3>
<p><b>Value:</b></p>
<pre>    (uint8_t)((uint16_t)(x) &amp; UINT16_C(0xff)), \
    (uint8_t)(((uint16_t)(x) &gt;&gt; 8) &amp; UINT16_C(0xff))</pre>

<p>Split a literal 16 bit unsigned integer into two bytes separated by a comma according to the platform endianness.</p>

<p><b>Parameters</b></p>
<p><i>x</i> A uint16_t literal value.</p>
<p><b>Returns</b></p>
<p>Two uint8_t literals separated by a coma.</p>
<p>Definition at line <b>162</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6( a, b, c, d, e, f, g, h)</h3>
<p><b>Value:</b></p>
<pre>    {{ \
        RTE_IPV6_U16_SPLIT(a), \
        RTE_IPV6_U16_SPLIT(b), \
        RTE_IPV6_U16_SPLIT(c), \
        RTE_IPV6_U16_SPLIT(d), \
        RTE_IPV6_U16_SPLIT(e), \
        RTE_IPV6_U16_SPLIT(f), \
        RTE_IPV6_U16_SPLIT(g), \
        RTE_IPV6_U16_SPLIT(h) \
    }}</pre>

<p>Shorthand to define a literal IPv6 address based on 16bit unsigned integers.</p>

<p><b>Parameters</b></p>
<p><i>a,b,c,d,e,f,g,h</i> uint8_t literals that will be passed to <b>RTE_IPV6_U16_SPLIT(x)</b>.</p>
<p><b>Returns</b></p>
<p>A literal <b>rte_ipv6_addr</b> value suitable for static initialization.</p>
<p>Definition at line <b>179</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_FMT '%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x:%02x%02x'</h3>
<p>printf() format element for <b>rte_ipv6_addr</b> structures. To be used along with <b>RTE_IPV6_ADDR_SPLIT(ip)</b>.</p>
<p>Definition at line <b>195</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_SPLIT( ip)</h3>
<p><b>Value:</b></p>
<pre>    ((uint8_t)(ip)-&gt;a[0]), \
    ((uint8_t)(ip)-&gt;a[1]), \
    ((uint8_t)(ip)-&gt;a[2]), \
    ((uint8_t)(ip)-&gt;a[3]), \
    ((uint8_t)(ip)-&gt;a[4]), \
    ((uint8_t)(ip)-&gt;a[5]), \
    ((uint8_t)(ip)-&gt;a[6]), \
    ((uint8_t)(ip)-&gt;a[7]), \
    ((uint8_t)(ip)-&gt;a[8]), \
    ((uint8_t)(ip)-&gt;a[9]), \
    ((uint8_t)(ip)-&gt;a[10]), \
    ((uint8_t)(ip)-&gt;a[11]), \
    ((uint8_t)(ip)-&gt;a[12]), \
    ((uint8_t)(ip)-&gt;a[13]), \
    ((uint8_t)(ip)-&gt;a[14]), \
    ((uint8_t)(ip)-&gt;a[15])</pre>

<p>For use with <b>RTE_IPV6_ADDR_FMT</b>. E.g.:</p>

<pre>printf(RTE_IPV6_ADDR_FMT &quot;\n&quot;, RTE_IPV6_ADDR_SPLIT(&amp;ip));</pre>
<p><b>Parameters</b></p>
<p><i>ip</i> A struct <b>rte_ipv6_addr</b> pointer.</p>
<p><b>Returns</b></p>
<p>A set of 16 uint8_t values separated by comas for use in printf().</p>
<p>Definition at line <b>210</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_MASK_FULL <b>RTE_IPV6</b>(0xffff, 0xffff, 0xffff, 0xffff, 0xffff, 0xffff, 0xffff, 0xffff)</h3>
<p>Full IPv6 mask. NB: this is not a valid/routable IPv6 address.</p>
<p>Definition at line <b>229</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_UNSPEC <b>RTE_IPV6</b>(0, 0, 0, 0, 0, 0, 0, 0)</h3>
<p>Unspecified IPv6 address as defined in RFC 4291, section 2.5.2.</p>
<p>Definition at line <b>233</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_LOOPBACK <b>RTE_IPV6</b>(0, 0, 0, 0, 0, 0, 0, 1)</h3>
<p>Loopback IPv6 address as defined in RFC 4291, section 2.5.3.</p>
<p>Definition at line <b>251</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_ALLNODES_IFACE_LOCAL <b>RTE_IPV6</b>(0xff01, 0, 0, 0, 0, 0, 0, 1)</h3>
<p>Interface-local all-nodes multicast address as defined in RFC 4291, section 2.7.1.</p>
<p>Definition at line <b>383</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_ALLNODES_LINK_LOCAL <b>RTE_IPV6</b>(0xff02, 0, 0, 0, 0, 0, 0, 1)</h3>
<p>Link-local all-nodes multicast address as defined in RFC 4291, section 2.7.1.</p>
<p>Definition at line <b>385</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_ALLROUTERS_IFACE_LOCAL <b>RTE_IPV6</b>(0xff01, 0, 0, 0, 0, 0, 0, 2)</h3>
<p>Interface-local all-routers multicast address as defined in RFC 4291, section 2.7.1.</p>
<p>Definition at line <b>387</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_ALLROUTERS_LINK_LOCAL <b>RTE_IPV6</b>(0xff02, 0, 0, 0, 0, 0, 0, 2)</h3>
<p>Link-local all-routers multicast address as defined in RFC 4291, section 2.7.1.</p>
<p>Definition at line <b>389</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_ADDR_ALLROUTERS_SITE_LOCAL <b>RTE_IPV6</b>(0xff05, 0, 0, 0, 0, 0, 0, 2)</h3>
<p>Site-local all-routers multicast address as defined in RFC 4291, section 2.7.1.</p>
<p>Definition at line <b>391</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_MIN_MTU 1280</h3>
<p>Minimum MTU for IPv6, see RFC 8200.</p>
<p>Definition at line <b>542</b> of file <b>rte_ip6.h</b>.</p> <h3>#define RTE_IPV6_EHDR_MF_SHIFT 0</h3>
<p>IPv6 fragment extension header.</p>
<p>Definition at line <b>746</b> of file <b>rte_ip6.h</b>.</p> <h2>Enumeration Type Documentation</h2> <h3>enum <b>rte_ipv6_mc_scope</b></h3>
<p>IPv6 multicast scope values as defined in RFC 4291, section 2.7.</p>
<p><b>Enumerator</b> <br/>
</p>
<dl> 
<dt><b><i>RTE_IPV6_MC_SCOPE_NONE </i></b></dt> 
<dd>Invalid multicast scope.</dd> 
<dt><b><i>RTE_IPV6_MC_SCOPE_IFACELOCAL </i></b></dt> 
<dd>Interface-local multicast scope.</dd> 
<dt><b><i>RTE_IPV6_MC_SCOPE_LINKLOCAL </i></b></dt> 
<dd>Link-local multicast scope.</dd> 
<dt><b><i>RTE_IPV6_MC_SCOPE_SITELOCAL </i></b></dt> 
<dd>Site-local multicast scope.</dd> 
<dt><b><i>RTE_IPV6_MC_SCOPE_ORGLOCAL </i></b></dt> 
<dd>Organizational-local multicast scope.</dd> 
<dt><b><i>RTE_IPV6_MC_SCOPE_GLOBAL </i></b></dt> 
<dd>Global multicast scope.</dd>
</dl>
<p>Definition at line <b>348</b> of file <b>rte_ip6.h</b>.</p> <h2>Function Documentation</h2> <h3>bool rte_ipv6_addr_eq (const struct <b>rte_ipv6_addr</b> * a, const struct <b>rte_ipv6_addr</b> * b) [inline], [static]</h3>
<p>Check if two IPv6 Addresses are equal.</p>

<p><b>Parameters</b></p>
<p><i>a</i> The first address.
<br/>
<i>b</i> The second address.</p>
<p><b>Returns</b></p>
<p>true if both addresses are identical.</p>
<p>Definition at line <b>68</b> of file <b>rte_ip6.h</b>.</p> <h3>void rte_ipv6_addr_mask (struct <b>rte_ipv6_addr</b> * ip, uint8_t depth) [inline], [static]</h3>
<p>Mask an IPv6 address using the specified depth.</p>

<p>Leave untouched one bit per unit in the depth variable and set the rest to 0.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to mask.
<br/>
<i>depth</i> All bits starting from this bit number will be set to zero.</p>
<p>Definition at line <b>84</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_eq_prefix (const struct <b>rte_ipv6_addr</b> * a, const struct <b>rte_ipv6_addr</b> * b, uint8_t depth) [inline], [static]</h3>
<p>Check if two IPv6 addresses belong to the same network prefix.</p>

<p><b>Parameters</b></p>
<p><i>a</i> The first address or network.
<br/>
<i>b</i> The second address or network.
<br/>
<i>depth</i> The network prefix length.</p>
<p><b>Returns</b></p>
<p>true if the first depth bits of both addresses are identical.</p>
<p>Definition at line <b>109</b> of file <b>rte_ip6.h</b>.</p> <h3>uint8_t rte_ipv6_mask_depth (const struct <b>rte_ipv6_addr</b> * mask) [inline], [static]</h3>
<p>Get the depth of a given IPv6 address mask.</p>

<p><b>Parameters</b></p>
<p><i>mask</i> The address mask.</p>
<p><b>Returns</b></p>
<p>The number of consecutive bits set to 1 starting from the beginning of the mask.</p>
<p>Definition at line <b>132</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_unspec (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is unspecified as defined in RFC 4291, section 2.5.2.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is the unspecified address (all zeroes).</p>
<p>Definition at line <b>244</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_loopback (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is the loopback address as defined in RFC 4291, section 2.5.3.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is the loopback address (all zeroes except the last bit).</p>
<p>Definition at line <b>263</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_linklocal (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is link-local as defined in RFC 4291, section 2.5.6.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is a link-local address.</p>
<p>Definition at line <b>278</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_sitelocal (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is site-local as defined in RFC 4291, section 2.5.7.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is a site-local address.</p>
<p>Definition at line <b>292</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_v4compat (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is an IPv4-compatible address as defined in RFC 4291, section 2.5.5.1.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is an IPv4-compatible address.</p>
<p>Definition at line <b>307</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_v4mapped (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is an IPv4-mapped address as defined in RFC 4291, section 2.5.5.2.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is an IPv4-mapped address.</p>
<p>Definition at line <b>325</b> of file <b>rte_ip6.h</b>.</p> <h3>bool rte_ipv6_addr_is_mcast (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Check if an IPv6 address is multicast as defined in RFC 4291, section 2.7.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address to check.</p>
<p><b>Returns</b></p>
<p>true if the address is multicast.</p>
<p>Definition at line <b>340</b> of file <b>rte_ip6.h</b>.</p> <h3>enum <b>rte_ipv6_mc_scope</b> <b>rte_ipv6_mc_scope</b> (const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Extract the IPv6 multicast scope value as defined in RFC 4291, section 2.7.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The address from which to get the multicast scope.</p>
<p><b>Returns</b></p>
<p>The multicast scope of the address, or <b>RTE_IPV6_MC_SCOPE_NONE</b> if the address is not multicast.</p>
<p>Definition at line <b>373</b> of file <b>rte_ip6.h</b>.</p> <h3>void rte_ipv6_solnode_from_addr (struct <b>rte_ipv6_addr</b> * sol, const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Convert a unicast or anycast IPv6 address to a solicited-node multicast address as defined in RFC 4291, section 2.7.1.</p>

<p><b>Parameters</b></p>
<p><i>sol</i> The IPv6 solicited-node multicast address to generate.
<br/>
<i>ip</i> A unicast or anycast address.</p>
<p>Definition at line <b>434</b> of file <b>rte_ip6.h</b>.</p> <h3>void rte_ether_mcast_from_ipv6 (struct rte_ether_addr * mac, const struct <b>rte_ipv6_addr</b> * ip) [inline], [static]</h3>
<p>Generate a multicast Ethernet address from a multicast IPv6 address as defined in RFC 2464, section 7.</p>

<p><b>Parameters</b></p>
<p><i>mac</i> The multicast Ethernet address to generate.
<br/>
<i>ip</i> A multicast IPv6 address.</p>
<p>Definition at line <b>456</b> of file <b>rte_ip6.h</b>.</p> <h3>struct __rte_aligned (2 )</h3>
<p>IPv6 Header</p>

<p>IPv6 Routing Extension Header &lt; IP version, traffic class &amp; flow label.</p>

<p>&lt; Flow label</p>

<p>&lt; ECN</p>

<p>&lt; Differentiated services</p>

<p>&lt; Version</p>

<p>&lt; IP payload size, including ext. headers</p>

<p>&lt; Protocol, next header.</p>

<p>&lt; Hop limits.</p>

<p>&lt; IP address of source host.</p>

<p>&lt; IP address of destination host(s).</p>

<p>&lt; Protocol, next header.</p>

<p>&lt; Header length.</p>

<p>&lt; Extension header type.</p>

<p>&lt; Valid segments number.</p>

<p>&lt; Packet control data per type.</p>

<p>&lt; The last_entry field of SRH</p>

<p>&lt; Packet flag.</p>

<p>&lt; Packet tag.</p>

<p>&lt; Next header type</p>

<p>&lt; Reserved</p>

<p>&lt; All fragmentation data</p>

<p>&lt; Packet ID</p>
<p>Definition at line <b>456</b> of file <b>rte_ip6.h</b>.</p> <h3>int rte_ipv6_check_version (const struct rte_ipv6_hdr * ip) [inline], [static]</h3>
<p>Check that the IPv6 header version field is valid according to RFC 8200 section 3.</p>

<p><b>Parameters</b></p>
<p><i>ip</i> The IPv6 header.</p>
<p><b>Returns</b></p>
<p>0 if the version field is valid. -EINVAL otherwise.</p>
<p>Definition at line <b>502</b> of file <b>rte_ip6.h</b>.</p> <h3>uint16_t rte_ipv6_phdr_cksum (const struct rte_ipv6_hdr * ipv6_hdr, uint64_t ol_flags) [inline], [static]</h3>
<p>Process the pseudo-header checksum of an IPv6 header.</p>

<p>Depending on the ol_flags, the pseudo-header checksum expected by the drivers is not the same. For instance, when TSO is enabled, the IPv6 payload length must not be included in the packet.</p>

<p>When ol_flags is 0, it computes the standard pseudo-header checksum.</p>

<p><b>Parameters</b></p>
<p><i>ipv6_hdr</i> The pointer to the contiguous IPv6 header.
<br/>
<i>ol_flags</i> The ol_flags of the associated mbuf.</p>
<p><b>Returns</b></p>
<p>The non-complemented checksum to set in the L4 header.</p>
<p>Definition at line <b>561</b> of file <b>rte_ip6.h</b>.</p> <h3>uint16_t rte_ipv6_udptcp_cksum (const struct rte_ipv6_hdr * ipv6_hdr, const void * l4_hdr) [inline], [static]</h3>
<p>Process the IPv6 UDP or TCP checksum.</p>

<p>The IPv6 header must not be followed by extension headers. The layer 4 checksum must be set to 0 in the L4 header by the caller.</p>

<p><b>Parameters</b></p>
<p><i>ipv6_hdr</i> The pointer to the contiguous IPv6 header.
<br/>
<i>l4_hdr</i> The pointer to the beginning of the L4 header.</p>
<p><b>Returns</b></p>
<p>The complemented checksum to set in the L4 header.</p>
<p>Definition at line <b>615</b> of file <b>rte_ip6.h</b>.</p> <h3>uint16_t rte_ipv6_udptcp_cksum_mbuf (const struct <b>rte_mbuf</b> * m, const struct rte_ipv6_hdr * ipv6_hdr, uint16_t l4_off) [inline], [static]</h3>
<p>Process the IPv6 UDP or TCP checksum of a packet.</p>

<p>The IPv6 header must not be followed by extension headers. The layer 4 checksum must be set to 0 in the L4 header by the caller.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>ipv6_hdr</i> The pointer to the contiguous IPv6 header.
<br/>
<i>l4_off</i> The offset in bytes to start L4 checksum.</p>
<p><b>Returns</b></p>
<p>The complemented checksum to set in the L4 header.</p>
<p>Definition at line <b>672</b> of file <b>rte_ip6.h</b>.</p> <h3>int rte_ipv6_udptcp_cksum_verify (const struct rte_ipv6_hdr * ipv6_hdr, const void * l4_hdr) [inline], [static]</h3>
<p>Validate the IPv6 UDP or TCP checksum.</p>

<p>In case of UDP, the caller must first check if udp_hdr-&gt;dgram_cksum is 0: this is either invalid or means no checksum in some situations. See 8.1 (Upper-Layer Checksums) in RFC 8200.</p>

<p><b>Parameters</b></p>
<p><i>ipv6_hdr</i> The pointer to the contiguous IPv6 header.
<br/>
<i>l4_hdr</i> The pointer to the beginning of the L4 header.</p>
<p><b>Returns</b></p>
<p>Return 0 if the checksum is correct, else -1.</p>
<p>Definition at line <b>705</b> of file <b>rte_ip6.h</b>.</p> <h3>int rte_ipv6_udptcp_cksum_mbuf_verify (const struct <b>rte_mbuf</b> * m, const struct rte_ipv6_hdr * ipv6_hdr, uint16_t l4_off) [inline], [static]</h3>
<p>Validate the IPv6 UDP or TCP checksum of a packet.</p>

<p>In case of UDP, the caller must first check if udp_hdr-&gt;dgram_cksum is 0: this is either invalid or means no checksum in some situations. See 8.1 (Upper-Layer Checksums) in RFC 8200.</p>

<p><b>Parameters</b></p>
<p><i>m</i> The pointer to the mbuf.
<br/>
<i>ipv6_hdr</i> The pointer to the contiguous IPv6 header.
<br/>
<i>l4_off</i> The offset in bytes to start L4 checksum.</p>
<p><b>Returns</b></p>
<p>Return 0 if the checksum is correct, else -1.</p>
<p>Definition at line <b>733</b> of file <b>rte_ip6.h</b>.</p> <h3>int rte_ipv6_get_next_ext (const uint8_t * p, int proto, size_t * ext_len) [inline], [static]</h3>
<p>Parse next IPv6 header extension</p>

<p>This function checks if proto number is an IPv6 extensions and parses its data if so, providing information on next header and extension length.</p>

<p><b>Parameters</b></p>
<p><i>p</i> Pointer to an extension raw data.
<br/>
<i>proto</i> Protocol number extracted from the &quot;next header&quot; field from the IPv6 header or the previous extension.
<br/>
<i>ext_len</i> Extension data length.</p>
<p><b>Returns</b></p>
<p>next protocol number if proto is an IPv6 extension, -EINVAL otherwise</p>
<p>Definition at line <b>787</b> of file <b>rte_ip6.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
