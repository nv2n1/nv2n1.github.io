---
title: "rte_pdcp_group(3)"
name: "rte_pdcp_group"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pdcp_group/"
description: "rte_pdcp_group"
---

<p>rte_pdcp_group</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pdcp_group.h&gt;</code></pre><h3>Data Fields</h3><p>union { } id struct rte_mbuf ** m uint32_t cnt int32_t rc</p><h2>Detailed Description</h2>
<p>Group packets belonging to same PDCP entity.</p>
<p>Definition at line <b>29</b> of file <b>rte_pdcp_group.h</b>.</p> <h2>Field Documentation</h2> <h3>union { ... } id</h3>
<p>Grouped by value</p> <h3>struct <b>rte_mbuf</b>** m</h3>
<p>Start of the group</p>
<p>Definition at line <b>34</b> of file <b>rte_pdcp_group.h</b>.</p> <h3>uint32_t cnt</h3>
<p>Number of entries in the group</p>
<p>Definition at line <b>35</b> of file <b>rte_pdcp_group.h</b>.</p> <h3>int32_t rc</h3>
<p>Status code associated with the group</p>
<p>Definition at line <b>36</b> of file <b>rte_pdcp_group.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
