---
title: "rte_dtls_hdr(3)"
name: "rte_dtls_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dtls_hdr/"
description: "rte_dtls_hdr"
---

<p>rte_dtls_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_dtls.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t type rte_be16_t version uint64_t sequence_number: 48 uint64_t epoch: 16 rte_be16_t length</p><h2>Detailed Description</h2>
<p>DTLS Header</p>
<p>Definition at line <b>33</b> of file <b>rte_dtls.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t type</h3>
<p>Content type of DTLS packet. Defined as RTE_DTLS_TYPE_*.</p>
<p>Definition at line <b>35</b> of file <b>rte_dtls.h</b>.</p> <h3><b>rte_be16_t</b> version</h3>
<p>DTLS Version defined as RTE_DTLS_VERSION*.</p>
<p>Definition at line <b>37</b> of file <b>rte_dtls.h</b>.</p> <h3>uint64_t sequence_number</h3>
<p>The sequence number for the DTLS record.</p>
<p>Definition at line <b>40</b> of file <b>rte_dtls.h</b>.</p> <h3>uint64_t epoch</h3>
<p>A counter value that is incremented on every cipher state change.</p>
<p>Definition at line <b>42</b> of file <b>rte_dtls.h</b>.</p> <h3><b>rte_be16_t</b> length</h3>
<p>The length (in bytes) of the following DTLS packet.</p>
<p>Definition at line <b>50</b> of file <b>rte_dtls.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
