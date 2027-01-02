---
title: "rte_vxlan_hdr(3)"
name: "rte_vxlan_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vxlan_hdr/"
description: "rte_vxlan_hdr"
---

<p>rte_vxlan_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vxlan.h&gt;</code></pre><h2>Detailed Description</h2>
<p>VXLAN protocol header. Contains the 8-bit flag, 24-bit VXLAN Network Identifier and Reserved fields (24 bits and 8 bits)</p>
<p>Definition at line <b>30</b> of file <b>rte_vxlan.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be32_t</b> vx_flags</h3>
<p>flags (8 bits) + extensions (24 bits).</p>
<p>Definition at line <b>32</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flags</h3>
<p>Default is I bit, others are extensions.</p>
<p>Definition at line <b>35</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_g</h3>
<p>GBP bit.</p>
<p>Definition at line <b>38</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_ver</h3>
<p>GPE Protocol Version.</p>
<p>Definition at line <b>40</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_i</h3>
<p>VNI bit.</p>
<p>Definition at line <b>41</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_p</h3>
<p>GPE Next Protocol bit.</p>
<p>Definition at line <b>42</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_b</h3>
<p>GPE Ingress-Replicated BUM.</p>
<p>Definition at line <b>43</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_o</h3>
<p>GPE OAM Packet bit.</p>
<p>Definition at line <b>44</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_d</h3>
<p>GBP Don't Learn bit.</p>
<p>Definition at line <b>61</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flag_a</h3>
<p>GBP Applied bit.</p>
<p>Definition at line <b>63</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint16_t policy_id</h3>
<p>GBP Identifier.</p>
<p>Definition at line <b>73</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t proto</h3>
<p>GPE Next protocol.</p>
<p>Definition at line <b>76</b> of file <b>rte_vxlan.h</b>.</p> <h3><b>rte_be32_t</b> vx_vni</h3>
<p>VNI (24 bits) + reserved (8 bits).</p>
<p>Definition at line <b>89</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t vni[3]</h3>
<p>VXLAN Identifier.</p>
<p>Definition at line <b>91</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t rsvd1</h3>
<p>Reserved.</p>
<p>Definition at line <b>93</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t last_rsvd</h3>
<p>Reserved.</p>
<p>Definition at line <b>94</b> of file <b>rte_vxlan.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
