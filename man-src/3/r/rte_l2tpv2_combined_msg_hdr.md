---
title: "rte_l2tpv2_combined_msg_hdr(3)"
name: "rte_l2tpv2_combined_msg_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_l2tpv2_combined_msg_hdr/"
description: "rte_l2tpv2_combined_msg_hdr"
---

<p>rte_l2tpv2_combined_msg_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_l2tpv2.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_l2tpv2_common_hdr common</p><h2>Detailed Description</h2>
<p>L2TPv2 Combined Message Header Format: Common Header + Options</p>
<p>Definition at line <b>216</b> of file <b>rte_l2tpv2.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_l2tpv2_common_hdr</b> common</h3>
<p>common header</p>
<p>Definition at line <b>217</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_with_all_options</b> type0</h3>
<p>header with all options</p>
<p>Definition at line <b>220</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_without_length</b> type1</h3>
<p>header with all options except length</p>
<p>Definition at line <b>222</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_without_ns_nr</b> type2</h3>
<p>header with all options except ns/nr</p>
<p>Definition at line <b>224</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_without_offset</b> type3</h3>
<p>header with all options except offset</p>
<p>Definition at line <b>226</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_with_offset</b> type4</h3>
<p>header with offset options</p>
<p>Definition at line <b>228</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_with_ns_nr</b> type5</h3>
<p>header with ns/nr options</p>
<p>Definition at line <b>230</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_with_length</b> type6</h3>
<p>header with length option</p>
<p>Definition at line <b>232</b> of file <b>rte_l2tpv2.h</b>.</p> <h3>struct <b>rte_l2tpv2_msg_without_all_options</b> type7</h3>
<p>header without all options</p>
<p>Definition at line <b>234</b> of file <b>rte_l2tpv2.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
