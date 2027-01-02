---
title: "rte_port_sym_crypto_reader_params(3)"
name: "rte_port_sym_crypto_reader_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_port_sym_crypto_reader_params/"
description: "rte_port_sym_crypto_reader_params"
---

<p>rte_port_sym_crypto_reader_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_port_sym_crypto.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t cryptodev_id uint16_t queue_id rte_port_sym_crypto_reader_callback_fn f_callback void * arg_callback</p><h2>Detailed Description</h2>
<p>Crypto_reader port parameters</p>
<p>Definition at line <b>31</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t cryptodev_id</h3>
<p>Target cryptodev ID.</p>
<p>Definition at line <b>33</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h3>uint16_t queue_id</h3>
<p>Target cryptodev Queue Pair ID.</p>
<p>Definition at line <b>36</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h3><b>rte_port_sym_crypto_reader_callback_fn</b> f_callback</h3>
<p>Crypto reader post callback function.</p>
<p>Definition at line <b>39</b> of file <b>rte_port_sym_crypto.h</b>.</p> <h3>void* arg_callback</h3>
<p>Crypto reader post callback function arguments.</p>
<p>Definition at line <b>42</b> of file <b>rte_port_sym_crypto.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
