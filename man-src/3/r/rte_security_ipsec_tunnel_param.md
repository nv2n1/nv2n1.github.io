---
title: "rte_security_ipsec_tunnel_param(3)"
name: "rte_security_ipsec_tunnel_param"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_ipsec_tunnel_param/"
description: "rte_security_ipsec_tunnel_param"
---

<p>rte_security_ipsec_tunnel_param</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_ipsec_tunnel_type type</p><h2>Detailed Description</h2>
<p>IPSEC tunnel parameters</p>

<p>These parameters are used to build outbound tunnel headers.</p>
<p>Definition at line <b>70</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_ipsec_tunnel_type</b> type</h3>
<p>Tunnel type: IPv4 or IPv6</p>
<p>Definition at line <b>71</b> of file <b>rte_security.h</b>.</p> <h3>struct in_addr src_ip</h3>
<p>IPv4 source address</p>
<p>Definition at line <b>75</b> of file <b>rte_security.h</b>.</p> <h3>struct in_addr dst_ip</h3>
<p>IPv4 destination address</p>
<p>Definition at line <b>77</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t dscp</h3>
<p>IPv4 Differentiated Services Code Point</p>

<p>IPv6 Differentiated Services Code Point</p>
<p>Definition at line <b>79</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t df</h3>
<p>IPv4 Don't Fragment bit</p>
<p>Definition at line <b>81</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t ttl</h3>
<p>IPv4 Time To Live</p>
<p>Definition at line <b>83</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } ipv4</h3>
<p>IPv4 header parameters</p> <h3>struct <b>rte_ipv6_addr</b> src_addr</h3>
<p>IPv6 source address</p>
<p>Definition at line <b>88</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_ipv6_addr</b> dst_addr</h3>
<p>IPv6 destination address</p>
<p>Definition at line <b>90</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t flabel</h3>
<p>IPv6 flow label</p>
<p>Definition at line <b>94</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t hlimit</h3>
<p>IPv6 hop limit</p>
<p>Definition at line <b>96</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } ipv6</h3>
<p>IPv6 header parameters</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
