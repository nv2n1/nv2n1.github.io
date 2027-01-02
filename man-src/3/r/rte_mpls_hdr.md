---
title: "rte_mpls_hdr(3)"
name: "rte_mpls_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mpls_hdr/"
description: "rte_mpls_hdr"
---

<p>rte_mpls_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_mpls.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t tag_msb uint8_t tag_lsb:4 uint8_t tc:3 uint8_t bs:1 uint8_t ttl</p><h2>Detailed Description</h2>
<p>MPLS header.</p>
<p>Definition at line <b>21</b> of file <b>rte_mpls.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> tag_msb</h3>
<p>Label(msb).</p>
<p>Definition at line <b>22</b> of file <b>rte_mpls.h</b>.</p> <h3>uint8_t tag_lsb</h3>
<p>Label(lsb).</p>
<p>Definition at line <b>24</b> of file <b>rte_mpls.h</b>.</p> <h3>uint8_t tc</h3>
<p>Traffic class.</p>
<p>Definition at line <b>25</b> of file <b>rte_mpls.h</b>.</p> <h3>uint8_t bs</h3>
<p>Bottom of stack.</p>
<p>Definition at line <b>26</b> of file <b>rte_mpls.h</b>.</p> <h3>uint8_t ttl</h3>
<p>Time to live.</p>
<p>Definition at line <b>32</b> of file <b>rte_mpls.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
