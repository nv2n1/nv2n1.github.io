---
title: "rte_eth_rss_conf(3)"
name: "rte_eth_rss_conf"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_eth_rss_conf/"
description: "rte_eth_rss_conf"
---

<p>rte_eth_rss_conf</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ethdev.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t * rss_key uint8_t rss_key_len uint64_t rss_hf enum rte_eth_hash_function algorithm</p><h2>Detailed Description</h2>
<p>A structure used to configure the Receive Side Scaling (RSS) feature of an Ethernet port.</p>
<p>Definition at line <b>522</b> of file <b>rte_ethdev.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t* rss_key</h3>
<p>In <b>rte_eth_dev_rss_hash_conf_get()</b>, the <i>rss_key_len</i> should be greater than or equal to the <i>hash_key_size</i> which get from <b>rte_eth_dev_info_get()</b> API. And the <i>rss_key</i> should contain at least <i>hash_key_size</i> bytes. If not meet these requirements, the query result is unreliable even if the operation returns success.</p>

<p>In <b>rte_eth_dev_rss_hash_update()</b> or <b>rte_eth_dev_configure()</b>, if <i>rss_key</i> is not NULL, the <i>rss_key_len</i> indicates the length of the <i>rss_key</i> in bytes and it should be equal to <i>hash_key_size</i>. If <i>rss_key</i> is NULL, drivers are free to use a random or a default key.</p>
<p>Definition at line <b>535</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint8_t rss_key_len</h3>
<p>hash key length in bytes.</p>
<p>Definition at line <b>536</b> of file <b>rte_ethdev.h</b>.</p> <h3>uint64_t rss_hf</h3>
<p>Indicates the type of packets or the specific part of packets to which RSS hashing is to be applied.</p>
<p>Definition at line <b>541</b> of file <b>rte_ethdev.h</b>.</p> <h3>enum <b>rte_eth_hash_function</b> algorithm</h3>
<p>Hash algorithm.</p>
<p>Definition at line <b>542</b> of file <b>rte_ethdev.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
