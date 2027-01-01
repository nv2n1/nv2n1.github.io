---
title: "rte_ecpri_msg_rm_access(3)"
name: "rte_ecpri_msg_rm_access"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ecpri_msg_rm_access/"
description: "rte_ecpri_msg_rm_access"
---

<p>rte_ecpri_msg_rm_access</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ecpri.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t ele_id:16 uint32_t rr:4 uint32_t rw:4 uint32_t rma_id:8 uint8_t addr [6] rte_be16_t length</p><h2>Detailed Description</h2>
<p>eCPRI Message Header of Type #4: Remote Memory Access</p>
<p>Definition at line <b>121</b> of file <b>rte_ecpri.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t ele_id</h3>
<p>Element ID</p>
<p>Definition at line <b>123</b> of file <b>rte_ecpri.h</b>.</p> <h3>uint32_t rr</h3>
<p>Req/Resp</p>
<p>Definition at line <b>124</b> of file <b>rte_ecpri.h</b>.</p> <h3>uint32_t rw</h3>
<p>Read/Write</p>
<p>Definition at line <b>125</b> of file <b>rte_ecpri.h</b>.</p> <h3>uint32_t rma_id</h3>
<p>Remote Memory Access ID</p>
<p>Definition at line <b>126</b> of file <b>rte_ecpri.h</b>.</p> <h3>uint8_t addr[6]</h3>
<p>48-bits address</p>
<p>Definition at line <b>133</b> of file <b>rte_ecpri.h</b>.</p> <h3><b>rte_be16_t</b> length</h3>
<p>number of bytes</p>
<p>Definition at line <b>134</b> of file <b>rte_ecpri.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
