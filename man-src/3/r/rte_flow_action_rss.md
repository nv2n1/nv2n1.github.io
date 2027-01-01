---
title: "rte_flow_action_rss(3)"
name: "rte_flow_action_rss"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_flow_action_rss/"
description: "rte_flow_action_rss"
---

<p>rte_flow_action_rss</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_flow.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_eth_hash_function func uint32_t level uint64_t types uint32_t key_len uint32_t queue_num const uint8_t * key const uint16_t * queue</p><h2>Detailed Description</h2>
<p>RTE_FLOW_ACTION_TYPE_RSS</p>

<p>Similar to QUEUE, except RSS is additionally performed on packets to spread them among several queues according to the provided parameters.</p>

<p>Unlike global RSS settings used by other DPDK APIs, unsetting the types field does not disable RSS in a flow rule. Doing so instead requests safe unspecified &quot;best-effort&quot; settings from the underlying PMD, which depending on the flow rule, may result in anything ranging from empty (single queue) to all-inclusive RSS.</p>

<p>Note: RSS hash result is stored in the hash.rss mbuf field which overlaps hash.fdir.lo. Since the MARK action sets the hash.fdir.hi field only, both can be requested simultaneously.</p>
<p>Definition at line <b>3484</b> of file <b>rte_flow.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_eth_hash_function</b> func</h3>
<p>RSS hash function to apply.</p>
<p>Definition at line <b>3485</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t level</h3>
<p>Packet encapsulation level RSS hash types apply to.</p>

<dl> 
<dt>•</dt> 
<dd>0 requests the default behavior. Depending on the packet type, it can mean outermost, innermost, anything in between or even no RSS.  </dd>
</dl>
<p>It basically stands for the innermost encapsulation level RSS can be performed on according to PMD and device capabilities.</p>
<ul> <li>1 requests RSS to be performed on the outermost packet encapsulation level.</li> <li>2 and subsequent values request RSS to be performed on the specified inner packet encapsulation level, from outermost to innermost (lower to higher values).</li>
</ul>
<p>Values other than 0 are not necessarily supported.</p>

<p>Requesting a specific RSS level on unrecognized traffic results in undefined behavior. For predictable results, it is recommended to make the flow rule pattern match packet headers up to the requested encapsulation level so that only matching traffic goes through.</p>
<p>Definition at line <b>3511</b> of file <b>rte_flow.h</b>.</p> <h3>uint64_t types</h3>
<p>Specific RSS hash types (see RTE_ETH_RSS_*).</p>
<p>Definition at line <b>3512</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t key_len</h3>
<p>Hash key length in bytes.</p>
<p>Definition at line <b>3513</b> of file <b>rte_flow.h</b>.</p> <h3>uint32_t queue_num</h3>
<p>Number of entries in queue.</p>
<p>Definition at line <b>3514</b> of file <b>rte_flow.h</b>.</p> <h3>const uint8_t* key</h3>
<p>Hash key.</p>
<p>Definition at line <b>3515</b> of file <b>rte_flow.h</b>.</p> <h3>const uint16_t* queue</h3>
<p>Queue indices to use.</p>
<p>Definition at line <b>3516</b> of file <b>rte_flow.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
