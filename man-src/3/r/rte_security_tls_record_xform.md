---
title: "rte_security_tls_record_xform(3)"
name: "rte_security_tls_record_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_tls_record_xform/"
description: "rte_security_tls_record_xform"
---

<p>rte_security_tls_record_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_tls_version ver enum rte_security_tls_sess_type type struct rte_security_tls_record_sess_options options struct rte_security_tls_record_lifetime life</p><h2>Detailed Description</h2>
<p>TLS record protocol session configuration.</p>

<p>This structure contains data required to create a TLS record security session.</p>
<p>Definition at line <b>678</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_tls_version</b> ver</h3>
<p>TLS record version.</p>
<p>Definition at line <b>680</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_tls_sess_type</b> type</h3>
<p>TLS record session type.</p>
<p>Definition at line <b>682</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_security_tls_record_sess_options</b> options</h3>
<p>TLS record session options.</p>
<p>Definition at line <b>684</b> of file <b>rte_security.h</b>.</p> <h3>struct <b>rte_security_tls_record_lifetime</b> life</h3>
<p>TLS record session lifetime.</p>
<p>Definition at line <b>686</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t seq_no</h3>
<p>Starting sequence number.</p>

<p>6B starting sequence number to be used.</p>
<p>Definition at line <b>691</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t imp_nonce[<b>RTE_SECURITY_DTLS_1_2_IMP_NONCE_LEN</b>]</h3>
<p>Implicit nonce to be used for AEAD algos.</p>
<p>Definition at line <b>693</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } tls_1_2</h3>
<p>TLS 1.2 parameters.</p> <h3>uint32_t min_payload_len</h3>
<p>Minimum payload length (in case of write sessions). For shorter inputs, the payload would be padded appropriately before performing crypto transformations.</p>
<p>Definition at line <b>707</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } tls_1_3</h3>
<p>TLS 1.3 parameters.</p> <h3>uint16_t epoch</h3>
<p>Epoch value to be used.</p>
<p>Definition at line <b>713</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t ar_win_sz</h3>
<p>Anti replay window size to enable sequence replay attack handling. Anti replay check is disabled if the window size is 0.</p>
<p>Definition at line <b>722</b> of file <b>rte_security.h</b>.</p> <h3>struct { ... } dtls_1_2</h3>
<p>DTLS 1.2 parameters</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
