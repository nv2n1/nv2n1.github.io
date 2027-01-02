---
title: "rte_gtp_psc_type1_hdr(3)"
name: "rte_gtp_psc_type1_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gtp_psc_type1_hdr/"
description: "rte_gtp_psc_type1_hdr"
---

<p>rte_gtp_psc_type1_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t ext_hdr_len uint8_t type:4 uint8_t qmp:1 uint8_t dl_delay_ind:1 uint8_t ul_delay_ind:1 uint8_t snp:1 uint8_t n_delay_ind:1 uint8_t spare_ul2:1 uint8_t qfi:6 uint8_t data [0]</p><h2>Detailed Description</h2>
<p>Optional extension for GTP with next_ext set to 0x85 type1 defined based on RFC 38415-g30</p>
<p>Definition at line <b>115</b> of file <b>rte_gtp.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t ext_hdr_len</h3>
<p>PDU ext hdr len in multiples of 4 bytes</p>
<p>Definition at line <b>116</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t type</h3>
<p>PDU type</p>
<p>Definition at line <b>118</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t qmp</h3>
<p>Qos Monitoring Packet</p>
<p>Definition at line <b>119</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t dl_delay_ind</h3>
<p>dl delay result presence</p>
<p>Definition at line <b>120</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t ul_delay_ind</h3>
<p>ul delay result presence</p>
<p>Definition at line <b>121</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t snp</h3>
<p>Sequence number presence ul</p>
<p>Definition at line <b>122</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t n_delay_ind</h3>
<p>N3/N9 delay result presence</p>
<p>Definition at line <b>123</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t spare_ul2</h3>
<p>spare up link bits</p>
<p>Definition at line <b>124</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t qfi</h3>
<p>Qos Flow Identifier</p>
<p>Definition at line <b>125</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t data[0]</h3>
<p>variable length data fields</p>
<p>Definition at line <b>136</b> of file <b>rte_gtp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
