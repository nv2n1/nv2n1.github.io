---
title: "rte_vxlan_gpe_hdr(3)"
name: "rte_vxlan_gpe_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_vxlan_gpe_hdr/"
description: "rte_vxlan_gpe_hdr"
---

<p>rte_vxlan_gpe_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_vxlan.h&gt;</code></pre><h2>Detailed Description</h2>
<p><b>Deprecated</b></p>  <p><b>See also</b></p>
<p><b>rte_vxlan_hdr</b></p>
<p>VXLAN-GPE protocol header (draft-ietf-nvo3-vxlan-gpe-05). Contains the 8-bit flag, 8-bit next-protocol, 24-bit VXLAN Network Identifier and Reserved fields (16 bits and 8 bits).</p>
<p>Definition at line <b>114</b> of file <b>rte_vxlan.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t vx_flags</h3>
<p>flag (8).</p>
<p>Definition at line <b>117</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t reserved[2]</h3>
<p>Reserved (16).</p>
<p>Definition at line <b>118</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t protocol</h3>
<p>next-protocol (8).</p>
<p>Definition at line <b>119</b> of file <b>rte_vxlan.h</b>.</p> <h3><b>rte_be32_t</b> vx_vni</h3>
<p>VNI (24) + Reserved (8).</p>
<p>Definition at line <b>120</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t flags</h3>
<p>Flags.</p>
<p>Definition at line <b>123</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t rsvd0[2]</h3>
<p>Reserved.</p>
<p>Definition at line <b>124</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t proto</h3>
<p>Next protocol.</p>
<p>Definition at line <b>125</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t vni[3]</h3>
<p>VXLAN identifier.</p>
<p>Definition at line <b>126</b> of file <b>rte_vxlan.h</b>.</p> <h3>uint8_t rsvd1</h3>
<p>Reserved.</p>
<p>Definition at line <b>127</b> of file <b>rte_vxlan.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
