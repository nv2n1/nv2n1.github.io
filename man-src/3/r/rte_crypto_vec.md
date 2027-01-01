---
title: "rte_crypto_vec(3)"
name: "rte_crypto_vec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_vec/"
description: "rte_crypto_vec"
---

<p>rte_crypto_vec</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>void * base rte_iova_t iova uint32_t len uint32_t tot_len</p><h2>Detailed Description</h2>
<p>Crypto IO Vector (in analogy with struct iovec) Supposed be used to pass input/output data buffers for crypto data-path functions.</p>
<p>Definition at line <b>34</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>void* base</h3>
<p>virtual address of the data buffer</p>
<p>Definition at line <b>36</b> of file <b>rte_crypto_sym.h</b>.</p> <h3><b>rte_iova_t</b> iova</h3>
<p>IOVA of the data buffer</p>
<p>Definition at line <b>38</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint32_t len</h3>
<p>length of the data buffer</p>
<p>Definition at line <b>40</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>uint32_t tot_len</h3>
<p>total buffer length</p>
<p>Definition at line <b>42</b> of file <b>rte_crypto_sym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
