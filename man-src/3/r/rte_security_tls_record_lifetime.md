---
title: "rte_security_tls_record_lifetime(3)"
name: "rte_security_tls_record_lifetime"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_tls_record_lifetime/"
description: "rte_security_tls_record_lifetime"
---

<p>rte_security_tls_record_lifetime</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t packets_soft_limit uint64_t packets_hard_limit</p><h2>Detailed Description</h2>
<p>Configure soft and hard lifetime of a TLS record session.</p>

<p>Lifetime of a TLS record session would specify the maximum number of packets that can be processed. TLS record processing operations would start failing once hard limit is reached.</p>

<p>Soft limits can be specified to generate notification when the TLS record session is approaching hard limits for lifetime. This would result in a warning returned in <b>rte_crypto_op.aux_flags</b><b>.</b></p>
<p>Definition at line <b>666</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t packets_soft_limit</h3>
<p>Soft expiry limit in number of packets</p>
<p>Definition at line <b>668</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t packets_hard_limit</h3>
<p>Hard expiry limit in number of packets</p>
<p>Definition at line <b>670</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
