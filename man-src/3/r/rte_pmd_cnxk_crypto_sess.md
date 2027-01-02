---
title: "rte_pmd_cnxk_crypto_sess(3)"
name: "rte_pmd_cnxk_crypto_sess"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_crypto_sess/"
description: "rte_pmd_cnxk_crypto_sess – Crypto CNXK PMD session structure."
---

<p>rte_pmd_cnxk_crypto_sess – Crypto CNXK PMD session structure.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk_crypto.h&gt;</code></pre><h3>Data Fields</h3><pre><code>enum rte_crypto_op_type op_type
enum rte_crypto_op_sess_type sess_type
union {
struct rte_security_session * sec_sess
struct rte_cryptodev_sym_session * crypto_sym_sess
struct rte_cryptodev_asym_session * crypto_asym_sess
};</code></pre><h2>Detailed Description</h2>
<p>Crypto CNXK PMD session structure.</p>
<p>This structure represents the session structure that would be used to store the session information.</p>
<p>Definition at line <b>81</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_crypto_op_type</b> op_type</h3>
<p>Crypto type (symmetric or asymmetric).</p>
<p>Definition at line <b>83</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>enum <b>rte_crypto_op_sess_type</b> sess_type</h3>
<p>Session type (Crypto or security).</p>
<p>Definition at line <b>85</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>struct rte_security_session* sec_sess</h3>
<p>Security session pointer.</p>
<p>Definition at line <b>89</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>struct rte_cryptodev_sym_session* crypto_sym_sess</h3>
<p>Crypto symmetric session pointer.</p>
<p>Definition at line <b>91</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>struct rte_cryptodev_asym_session* crypto_asym_sess</h3>
<p>Crypto asymmetric session pointer</p>
<p>Definition at line <b>93</b> of file <b>rte_pmd_cnxk_crypto.h</b>.</p> <h3>union { ... }</h3>
<p>Session pointer.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
