---
title: "rte_security_tls_record_sess_options(3)"
name: "rte_security_tls_record_sess_options"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_tls_record_sess_options/"
description: "rte_security_tls_record_sess_options"
---

<p>rte_security_tls_record_sess_options</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t iv_gen_disable: 1 uint32_t extra_padding_enable: 1</p><h2>Detailed Description</h2>
<p>TLS record session options</p>
<p>Definition at line <b>629</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t iv_gen_disable</h3>
<p>Disable IV generation in PMD.</p>

<ul> <li>1: Disable IV generation in PMD. When disabled, IV provided in <b>rte_crypto_op</b> will be used by the PMD.</li> <li>0: Enable IV generation in PMD. When enabled, PMD generated random value would be used and application is not required to provide IV.</li>
</ul>
<p>Definition at line <b>638</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t extra_padding_enable</h3>
<p>Enable extra padding</p>

<p>TLS allows user to pad the plain text to hide the actual size of the record. This is required to achieve traffic flow confidentiality in case of TLS/DTLS flows. This padding is in addition to the default padding performed by PMD (which ensures ciphertext is aligned to block size).</p>

<p>On supported devices, application may pass the required additional padding via <b>rte_crypto_op.aux_flags</b><b> field.</b></p>

<p>1 : Enable extra padding of the plain text provided. The extra padding value would be read from <b>rte_crypto_op.aux_flags</b><b>.</b></p>

<p>0 : Disable extra padding</p>
<p>Definition at line <b>654</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
