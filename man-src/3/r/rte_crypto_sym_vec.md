---
title: "rte_crypto_sym_vec(3)"
name: "rte_crypto_sym_vec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_crypto_sym_vec/"
description: "rte_crypto_sym_vec"
---

<p>rte_crypto_sym_vec</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_crypto_sym.h&gt;</code></pre><h3>Data Fields</h3><p>uint32_t num struct rte_crypto_sgl * src_sgl struct rte_crypto_sgl * dest_sgl struct rte_crypto_va_iova_ptr * iv struct rte_crypto_va_iova_ptr * digest int32_t * status</p><h2>Detailed Description</h2>
<p>Raw data operation descriptor. Supposed to be used with synchronous CPU crypto API call or asynchronous RAW data path API call.</p>
<p>Definition at line <b>71</b> of file <b>rte_crypto_sym.h</b>.</p> <h2>Field Documentation</h2> <h3>uint32_t num</h3>
<p>number of operations to perform</p>
<p>Definition at line <b>73</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_sgl</b>* src_sgl</h3>
<p>array of SGL vectors</p>
<p>Definition at line <b>75</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_sgl</b>* dest_sgl</h3>
<p>array of SGL vectors for OOP, keep it NULL for inplace</p>
<p>Definition at line <b>77</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_va_iova_ptr</b>* iv</h3>
<p>array of pointers to cipher IV</p>
<p>Definition at line <b>79</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_va_iova_ptr</b>* digest</h3>
<p>array of pointers to digest</p>
<p>Definition at line <b>81</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_va_iova_ptr</b>* auth_iv</h3>
<p>array of pointers to auth IV, used for chain operation</p>
<p>Definition at line <b>86</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>struct <b>rte_crypto_va_iova_ptr</b>* aad</h3>
<p>array of pointers to AAD, used for AEAD operation</p>
<p>Definition at line <b>88</b> of file <b>rte_crypto_sym.h</b>.</p> <h3>int32_t* status</h3>
<p>array of statuses for each operation:</p>
<ul> <li>0 on success</li> <li>errno on error</li>
</ul>
<p>Definition at line <b>96</b> of file <b>rte_crypto_sym.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
