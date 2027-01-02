---
title: "rte_tls_hdr(3)"
name: "rte_tls_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tls_hdr/"
description: "rte_tls_hdr"
---

<p>rte_tls_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tls.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type rte_be16_t version rte_be16_t length</p><h2>Detailed Description</h2>
<p>TLS Header</p>
<p>Definition at line <b>31</b> of file <b>rte_tls.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>Content type of TLS packet. Defined as RTE_TLS_TYPE_*.</p>
<p>Definition at line <b>33</b> of file <b>rte_tls.h</b>.</p> <h3><b>rte_be16_t</b> version</h3>
<p>TLS Version defined as RTE_TLS_VERSION*.</p>
<p>Definition at line <b>35</b> of file <b>rte_tls.h</b>.</p> <h3><b>rte_be16_t</b> length</h3>
<p>The length (in bytes) of the following TLS packet.</p>
<p>Definition at line <b>37</b> of file <b>rte_tls.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
