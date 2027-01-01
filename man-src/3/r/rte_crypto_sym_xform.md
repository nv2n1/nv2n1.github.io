---
title: "rte_crypto_sym_xform(3)"
name: "rte_crypto_sym_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_sym_xform/"
description: "rte_crypto_sym_xform"
---

<p>rte_crypto_sym_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_crypto_sym_xform * next enum rte_crypto_sym_xform_type type</p><h2>Detailed Description</h2>
<p>Symmetric crypto transform structure.</p>

<p>This is used to specify the crypto transforms required, multiple transforms can be chained together to specify a chain transforms such as authentication then cipher, or cipher then authentication. Each transform structure can hold a single transform, the type field is used to specify which transform is contained within the union</p>
<p>Definition at line <b>581</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_crypto_sym_xform</b>* next</h3>
<p>next xform in chain</p>
<p>Definition at line <b>582</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>enum <b>rte_crypto_sym_xform_type</b> type</h3>
<p>xform type</p>
<p>Definition at line <b>584</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_auth_xform</b> auth</h3>
<p>Authentication / hash xform</p>
<p>Definition at line <b>587</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_cipher_xform</b> cipher</h3>
<p>Cipher xform</p>
<p>Definition at line <b>589</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct rte_crypto_aead_xform aead</h3>
<p>AEAD xform</p>
<p>Definition at line <b>591</b> of file <b>rte_crypto_sym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
