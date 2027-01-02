---
title: "rte_swx_table_ops(3)"
name: "rte_swx_table_ops"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_table_ops/"
description: "rte_swx_table_ops"
---

<p>rte_swx_table_ops</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_table.h&gt;</code></pre><h3>Data Fields</h3><p>rte_swx_table_footprint_get_t footprint_get rte_swx_table_mailbox_size_get_t mailbox_size_get rte_swx_table_create_t create rte_swx_table_add_t add rte_swx_table_delete_t del rte_swx_table_lookup_t lkp rte_swx_table_free_t free</p><h2>Detailed Description</h2>
<p>Table operations.</p>
<p>Definition at line <b>284</b> of file <b>rte_swx_table.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_swx_table_footprint_get_t</b> footprint_get</h3>
<p>Table memory footprint get. Set to NULL when not supported.</p>
<p>Definition at line <b>286</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_table_mailbox_size_get_t</b> mailbox_size_get</h3>
<p>Table mailbox size get. When NULL, the mailbox size is 0.</p>
<p>Definition at line <b>289</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_table_create_t</b> create</h3>
<p>Table create. Must be non-NULL.</p>
<p>Definition at line <b>292</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_table_add_t</b> add</h3>
<p>Incremental table entry add. Set to NULL when not supported, in which case the existing table has to be destroyed and a new table built from scratch with the new entry included.</p>
<p>Definition at line <b>298</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_table_delete_t</b> del</h3>
<p>Incremental table entry delete. Set to NULL when not supported, in which case the existing table has to be destroyed and a new table built from scratch with the entry excluded.</p>
<p>Definition at line <b>304</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_table_lookup_t</b> lkp</h3>
<p>Table lookup. Must be non-NULL.</p>
<p>Definition at line <b>307</b> of file <b>rte_swx_table.h</b>.</p> <h3><b>rte_swx_table_free_t</b> free</h3>
<p>Table free. Must be non-NULL.</p>
<p>Definition at line <b>310</b> of file <b>rte_swx_table.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
