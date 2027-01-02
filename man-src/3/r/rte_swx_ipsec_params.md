---
title: "rte_swx_ipsec_params(3)"
name: "rte_swx_ipsec_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_swx_ipsec_params/"
description: "rte_swx_ipsec_params"
---

<p>rte_swx_ipsec_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_swx_ipsec.h&gt;</code></pre><h3>Data Fields</h3><p>const char * ring_in_name const char * ring_out_name const char * crypto_dev_name uint32_t crypto_dev_queue_pair_id struct rte_swx_ipsec_burst_size bsz uint32_t n_sa_max</p><h2>Detailed Description</h2>
<p>IPsec instance configuration parameters</p>
<p>Definition at line <b>92</b> of file <b>rte_swx_ipsec.h</b>.</p> <h2>Field Documentation</h2> <h3>const char* ring_in_name</h3>
<p>Input packet queue.</p>
<p>Definition at line <b>94</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>const char* ring_out_name</h3>
<p>Output packet queue.</p>
<p>Definition at line <b>97</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>const char* crypto_dev_name</h3>
<p>Crypto device name.</p>
<p>Definition at line <b>100</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>uint32_t crypto_dev_queue_pair_id</h3>
<p>Crypto device queue pair ID.</p>
<p>Definition at line <b>103</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>struct <b>rte_swx_ipsec_burst_size</b> bsz</h3>
<p>Burst size.</p>
<p>Definition at line <b>106</b> of file <b>rte_swx_ipsec.h</b>.</p> <h3>uint32_t n_sa_max</h3>
<p>Maximum number of SAs.</p>
<p>Definition at line <b>109</b> of file <b>rte_swx_ipsec.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
