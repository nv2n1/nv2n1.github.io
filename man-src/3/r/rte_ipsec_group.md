---
title: "rte_ipsec_group(3)"
name: "rte_ipsec_group"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_group/"
description: "rte_ipsec_group"
---

<p>rte_ipsec_group</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ipsec_group.h&gt;</code></pre><h3>Data Fields</h3><p>union { } id struct rte_mbuf ** m uint32_t cnt int32_t rc</p><h2>Detailed Description</h2>
<p>Used to group mbufs by some id. See below for particular usage.</p>
<p>Definition at line <b>27</b> of file <b>rte_ipsec_group.h</b>.</p> <h2>Field Documentation</h2> <h3>union { ... } id</h3>
<p>grouped by value</p> <h3>struct <b>rte_mbuf</b>** m</h3>
<p>start of the group</p>
<p>Definition at line <b>32</b> of file <b>rte_ipsec_group.h</b>.</p> <h3>uint32_t cnt</h3>
<p>number of entries in the group</p>
<p>Definition at line <b>33</b> of file <b>rte_ipsec_group.h</b>.</p> <h3>int32_t rc</h3>
<p>status code associated with the group</p>
<p>Definition at line <b>34</b> of file <b>rte_ipsec_group.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
