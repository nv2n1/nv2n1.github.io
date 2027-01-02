---
title: "rte_is_valid_assigned_ether_addr(3)"
name: "rte_is_valid_assigned_ether_addr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_is_valid_assigned_ether_addr/"
description: "rte_ether.h"
---

<p>rte_ether.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;assert.h&gt;
#include &lt;stdalign.h&gt;
#include &lt;stdint.h&gt;
#include &lt;stdio.h&gt;
#include &lt;rte_random.h&gt;
#include &lt;rte_mbuf.h&gt;
#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_ether_hdr struct rte_vlan_hdr</p><h3>Macros</h3><pre><code>#define RTE_ETHER_ADDR_LEN 6
#define RTE_ETHER_TYPE_LEN 2
#define RTE_ETHER_CRC_LEN 4
#define RTE_ETHER_HDR_LEN
#define RTE_ETHER_MIN_LEN 64
#define RTE_ETHER_MAX_LEN 1518
#define RTE_ETHER_MTU
#define RTE_VLAN_HLEN 4
#define RTE_ETHER_MAX_VLAN_FRAME_LEN (RTE_ETHER_MAX_LEN + RTE_VLAN_HLEN)
#define RTE_ETHER_MAX_JUMBO_FRAME_LEN 0x3F00
#define RTE_ETHER_MAX_VLAN_ID 4095
#define RTE_ETHER_MIN_MTU 68
#define RTE_ETHER_LOCAL_ADMIN_ADDR 0x02
#define RTE_ETHER_GROUP_ADDR 0x01
#define RTE_ETHER_ADDR_PRT_FMT '%02X:%02X:%02X:%02X:%02X:%02X'
#define RTE_ETHER_ADDR_BYTES(mac_addrs)
#define RTE_ETHER_TYPE_IPV4 0x0800
#define RTE_ETHER_TYPE_IPV6 0x86DD
#define RTE_ETHER_TYPE_ARP 0x0806
#define RTE_ETHER_TYPE_RARP 0x8035
#define RTE_ETHER_TYPE_VLAN 0x8100
#define RTE_ETHER_TYPE_QINQ 0x88A8
#define RTE_ETHER_TYPE_QINQ1 0x9100
#define RTE_ETHER_TYPE_QINQ2 0x9200
#define RTE_ETHER_TYPE_QINQ3 0x9300
#define RTE_ETHER_TYPE_PPPOE_DISCOVERY 0x8863
#define RTE_ETHER_TYPE_PPPOE_SESSION 0x8864
#define RTE_ETHER_TYPE_ETAG 0x893F
#define RTE_ETHER_TYPE_1588 0x88F7
#define RTE_ETHER_TYPE_SLOW 0x8809
#define RTE_ETHER_TYPE_TEB 0x6558
#define RTE_ETHER_TYPE_LLDP 0x88CC
#define RTE_ETHER_TYPE_MPLS 0x8847
#define RTE_ETHER_TYPE_MPLSM 0x8848
#define RTE_ETHER_TYPE_ECPRI 0xAEFE</code></pre><h3>Functions</h3><pre><code>struct __rte_aligned (2) rte_ether_addr
static int rte_is_same_ether_addr (const struct rte_ether_addr *ea1, const struct rte_ether_addr *ea2)
static int rte_is_zero_ether_addr (const struct rte_ether_addr *ea)
static int rte_is_unicast_ether_addr (const struct rte_ether_addr *ea)
static int rte_is_multicast_ether_addr (const struct rte_ether_addr *ea)
static int rte_is_broadcast_ether_addr (const struct rte_ether_addr *ea)
static int rte_is_universal_ether_addr (const struct rte_ether_addr *ea)
static int rte_is_local_admin_ether_addr (const struct rte_ether_addr *ea)
static int rte_is_valid_assigned_ether_addr (const struct rte_ether_addr *ea)
void rte_eth_random_addr (uint8_t *addr)
static void rte_ether_addr_copy (const struct rte_ether_addr *__restrict ea_from, struct rte_ether_addr *__restrict ea_to)
void rte_ether_format_addr (char *buf, uint16_t size, const struct rte_ether_addr *eth_addr)
int rte_ether_unformat_addr (const char *str, struct rte_ether_addr *eth_addr)
static int rte_vlan_strip (struct rte_mbuf *m)
static int rte_vlan_insert (struct rte_mbuf **m)</code></pre><h2>Detailed Description</h2>
<p>Ethernet Helpers in RTE</p>
<p>Definition in file <b>rte_ether.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_ETHER_ADDR_LEN 6</h3>
<p>Length of Ethernet address.</p>
<p>Definition at line <b>27</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_LEN 2</h3>
<p>Length of Ethernet type field.</p>
<p>Definition at line <b>28</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_CRC_LEN 4</h3>
<p>Length of Ethernet CRC.</p>
<p>Definition at line <b>29</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_HDR_LEN</h3>
<p><b>Value:</b></p>
<pre>    (RTE_ETHER_ADDR_LEN * 2 + \
        RTE_ETHER_TYPE_LEN)</pre>

<p>Length of Ethernet header.</p>
<p>Definition at line <b>30</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MIN_LEN 64</h3>
<p>Minimum frame len, including CRC.</p>
<p>Definition at line <b>33</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MAX_LEN 1518</h3>
<p>Maximum frame len, including CRC.</p>
<p>Definition at line <b>34</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MTU</h3>
<p><b>Value:</b></p>
<pre>    (RTE_ETHER_MAX_LEN - RTE_ETHER_HDR_LEN - \
        RTE_ETHER_CRC_LEN)</pre>

<p>Ethernet MTU.</p>
<p>Definition at line <b>35</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_VLAN_HLEN 4</h3>
<p>VLAN (IEEE 802.1Q) header length.</p>
<p>Definition at line <b>39</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MAX_VLAN_FRAME_LEN (<b>RTE_ETHER_MAX_LEN</b> + <b>RTE_VLAN_HLEN</b>)</h3>
<p>Maximum VLAN frame length (excluding QinQ), including CRC.</p>
<p>Definition at line <b>41</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MAX_JUMBO_FRAME_LEN 0x3F00</h3>
<p>Maximum Jumbo frame length, including CRC.</p>
<p>Definition at line <b>44</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MAX_VLAN_ID 4095</h3>
<p>Maximum VLAN ID.</p>
<p>Definition at line <b>47</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_MIN_MTU 68</h3>
<p>Minimum MTU for IPv4 packets, see RFC 791.</p>
<p>Definition at line <b>49</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_LOCAL_ADMIN_ADDR 0x02</h3>
<p>Locally assigned Eth. address.</p>
<p>Definition at line <b>85</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_GROUP_ADDR 0x01</h3>
<p>Multicast or broadcast Eth. address.</p>
<p>Definition at line <b>86</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_ADDR_PRT_FMT '%02X:%02X:%02X:%02X:%02X:%02X'</h3>
<p>Macro to print six-bytes of MAC address in hex format</p>
<p>Definition at line <b>248</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_ADDR_BYTES( mac_addrs)</h3>
<p><b>Value:</b></p>
<pre>                     ((mac_addrs)-&gt;addr_bytes[0]), \
                     ((mac_addrs)-&gt;addr_bytes[1]), \
                     ((mac_addrs)-&gt;addr_bytes[2]), \
                     ((mac_addrs)-&gt;addr_bytes[3]), \
                     ((mac_addrs)-&gt;addr_bytes[4]), \
                     ((mac_addrs)-&gt;addr_bytes[5])</pre>

<p>Macro to extract the MAC address bytes from rte_ether_addr struct</p>
<p>Definition at line <b>252</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_IPV4 0x0800</h3>
<p>IPv4 Protocol.</p>
<p>Definition at line <b>329</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_IPV6 0x86DD</h3>
<p>IPv6 Protocol.</p>
<p>Definition at line <b>330</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_ARP 0x0806</h3>
<p>Arp Protocol.</p>
<p>Definition at line <b>331</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_RARP 0x8035</h3>
<p>Reverse Arp Protocol.</p>
<p>Definition at line <b>332</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_VLAN 0x8100</h3>
<p>IEEE 802.1Q VLAN tagging.</p>
<p>Definition at line <b>333</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_QINQ 0x88A8</h3>
<p>IEEE 802.1ad QinQ tagging.</p>
<p>Definition at line <b>334</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_QINQ1 0x9100</h3>
<p>Deprecated QinQ VLAN.</p>
<p>Definition at line <b>335</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_QINQ2 0x9200</h3>
<p>Deprecated QinQ VLAN.</p>
<p>Definition at line <b>336</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_QINQ3 0x9300</h3>
<p>Deprecated QinQ VLAN.</p>
<p>Definition at line <b>337</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_PPPOE_DISCOVERY 0x8863</h3>
<p>PPPoE Discovery Stage.</p>
<p>Definition at line <b>338</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_PPPOE_SESSION 0x8864</h3>
<p>PPPoE Session Stage.</p>
<p>Definition at line <b>339</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_ETAG 0x893F</h3>
<p>IEEE 802.1BR E-Tag.</p>
<p>Definition at line <b>340</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_1588 0x88F7</h3>
<p>IEEE 802.1AS 1588 Precise Time Protocol.</p>
<p>Definition at line <b>341</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_SLOW 0x8809</h3>
<p>Slow protocols (LACP and Marker).</p>
<p>Definition at line <b>343</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_TEB 0x6558</h3>
<p>Transparent Ethernet Bridging.</p>
<p>Definition at line <b>344</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_LLDP 0x88CC</h3>
<p>LLDP Protocol.</p>
<p>Definition at line <b>345</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_MPLS 0x8847</h3>
<p>MPLS ethertype.</p>
<p>Definition at line <b>346</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_MPLSM 0x8848</h3>
<p>MPLS multicast ethertype.</p>
<p>Definition at line <b>347</b> of file <b>rte_ether.h</b>.</p> <h3>#define RTE_ETHER_TYPE_ECPRI 0xAEFE</h3>
<p>eCPRI ethertype (.1Q supported).</p>
<p>Definition at line <b>348</b> of file <b>rte_ether.h</b>.</p> <h2>Function Documentation</h2> <h3>struct __rte_aligned (2 )</h3>
<p>Ethernet address: A universally administered address is uniquely assigned to a device by its manufacturer. The first three octets (in transmission order) contain the Organizationally Unique Identifier (OUI). The following three (MAC-48 and EUI-48) octets are assigned by that organization with the only constraint of uniqueness. A locally administered address is assigned to a device by a network administrator and does not contain OUIs. See http://standards.ieee.org/regauth/groupmac/tutorial.html &lt; Addr bytes in tx order</p>
<p>Definition at line <b>1</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_same_ether_addr (const struct rte_ether_addr * ea1, const struct rte_ether_addr * ea2) [inline], [static]</h3>
<p>Check if two Ethernet addresses are the same.</p>

<p><b>Parameters</b></p>
<p><i>ea1</i> A pointer to the first ether_addr structure containing the ethernet address.
<br/>
<i>ea2</i> A pointer to the second ether_addr structure containing the ethernet address.</p>
<p><b>Returns</b></p>
<p>True (1) if the given two ethernet address are the same; False (0) otherwise.</p>
<p>Definition at line <b>102</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_zero_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is filled with zeros.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is filled with zeros; false (0) otherwise.</p>
<p>Definition at line <b>121</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_unicast_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is a unicast address.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is a unicast address; false (0) otherwise.</p>
<p>Definition at line <b>138</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_multicast_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is a multicast address.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is a multicast address; false (0) otherwise.</p>
<p>Definition at line <b>153</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_broadcast_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is a broadcast address.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is a broadcast address; false (0) otherwise.</p>
<p>Definition at line <b>168</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_universal_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is a universally assigned address.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is a universally assigned address; false (0) otherwise.</p>
<p>Definition at line <b>185</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_local_admin_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is a locally assigned address.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is a locally assigned address; false (0) otherwise.</p>
<p>Definition at line <b>200</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_is_valid_assigned_ether_addr (const struct rte_ether_addr * ea) [inline], [static]</h3>
<p>Check if an Ethernet address is a valid address. Checks that the address is a unicast address and is not filled with zeros.</p>

<p><b>Parameters</b></p>
<p><i>ea</i> A pointer to a ether_addr structure containing the ethernet address to check.</p>
<p><b>Returns</b></p>
<p>True (1) if the given ethernet address is valid; false (0) otherwise.</p>
<p>Definition at line <b>216</b> of file <b>rte_ether.h</b>.</p> <h3>void rte_eth_random_addr (uint8_t * addr)</h3>
<p>Generate a random Ethernet address that is locally administered and not multicast.</p>
<p><b>Parameters</b></p>
<p><i>addr</i> A pointer to Ethernet address.</p> <h3>void rte_ether_addr_copy (const struct rte_ether_addr *__restrict ea_from, struct rte_ether_addr *__restrict ea_to) [inline], [static]</h3>
<p>Copy an Ethernet address.</p>

<p><b>Parameters</b></p>
<p><i>ea_from</i> A pointer to a ether_addr structure holding the Ethernet address to copy.
<br/>
<i>ea_to</i> A pointer to a ether_addr structure where to copy the Ethernet address.</p>
<p>Definition at line <b>239</b> of file <b>rte_ether.h</b>.</p> <h3>void rte_ether_format_addr (char * buf, uint16_t size, const struct rte_ether_addr * eth_addr)</h3>
<p>Format 48bits Ethernet address in pattern xx:xx:xx:xx:xx:xx.</p>

<p><b>Parameters</b></p>
<p><i>buf</i> A pointer to buffer contains the formatted MAC address.
<br/>
<i>size</i> The format buffer size.
<br/>
<i>eth_addr</i> A pointer to a ether_addr structure.</p> <h3>int rte_ether_unformat_addr (const char * str, struct rte_ether_addr * eth_addr)</h3>
<p>Convert string with Ethernet address to an ether_addr.</p>

<p><b>Parameters</b></p>
<p><i>str</i> A pointer to buffer contains the formatted MAC address. Accepts either byte or word format separated by colon, hyphen or period.</p>
<p>The example formats are: XX:XX:XX:XX:XX:XX - Canonical form XX-XX-XX-XX-XX-XX - Windows and IEEE 802 XXXX.XXXX.XXXX - Cisco where XX is a hex digit: 0-9, a-f, or A-F. In the byte format, leading zeros are optional.</p>
<p><b>Parameters</b></p>
<p><i>eth_addr</i> A pointer to a ether_addr structure.</p>
<p><b>Returns</b></p>
<p>0 if successful -1 and sets rte_errno if invalid string</p> <h3>int rte_vlan_strip (struct <b>rte_mbuf</b> * m) [inline], [static]</h3>
<p>Extract VLAN tag information into mbuf</p>

<p>Software version of VLAN stripping</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p><b>Returns</b></p> <ul> <li>0: Success</li> <li>1: not a vlan packet</li>
</ul> <p>Definition at line <b>361</b> of file <b>rte_ether.h</b>.</p> <h3>int rte_vlan_insert (struct <b>rte_mbuf</b> ** m) [inline], [static]</h3>
<p>Insert VLAN tag into mbuf.</p>

<p>Software version of VLAN unstripping</p>

<p><b>Parameters</b></p>
<p><i>m</i> The packet mbuf.</p>
<p><b>Returns</b></p> <dl> 
<dt>•</dt> 
<dd>0: On success -EPERM: mbuf is shared overwriting would be unsafe -ENOSPC: not enough headroom in mbuf</dd>
</dl> <p>Definition at line <b>393</b> of file <b>rte_ether.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
