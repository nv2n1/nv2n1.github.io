---
title: "rte_eth_cman_info(3)"
name: "rte_eth_cman_info"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_cman_info/"
description: "rte_eth_cman_info"
---

<p>rte_eth_cman_info</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t modes_supported uint64_t objs_supported uint8_t rsvd [8]</p><h2>Detailed Description</h2>
<p><b>Warning</b></p>
<p><b>EXPERIMENTAL:</b> this structure may change, or be removed, without prior notice</p>
<p>A structure used to retrieve information of ethdev congestion management.</p>
<p>Definition at line <b>6079</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t modes_supported</h3>
<p>Set of supported congestion management modes</p>
<p><b>See also</b></p>
<p>enum <b>rte_cman_mode</b></p>
<p>Definition at line <b>6084</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t objs_supported</h3>
<p>Set of supported congestion management objects</p>
<p><b>See also</b></p>
<p>enum <b>rte_eth_cman_obj</b></p>
<p>Definition at line <b>6089</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t rsvd[8]</h3>
<p>Reserved for future fields. Always returned as 0 when <b>rte_eth_cman_info_get()</b> is invoked</p>
<p>Definition at line <b>6094</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
