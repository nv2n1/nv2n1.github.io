---
title: "rte_pmd_cnxk_ipsec_outb_sa(3)"
name: "rte_pmd_cnxk_ipsec_outb_sa"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pmd_cnxk_ipsec_outb_sa/"
description: "rte_pmd_cnxk_ipsec_outb_sa"
---

<p>rte_pmd_cnxk_ipsec_outb_sa</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_pmd_cnxk.h&gt;</code></pre><h3>Data Fields</h3><p>union { } w0 union { } w1 union { } w2 uint64_t rsvd8 uint8_t cipher_key [RTE_PMD_CNXK_CTX_MAX_CKEY_LEN] union rte_pmd_cnxk_ipsec_outb_iv iv union { } w10 union rte_pmd_cnxk_ipsec_outer_ip_hdr outer_hdr uint8_t hmac_opad_ipad [RTE_PMD_CNXK_CTX_MAX_OPAD_IPAD_LEN] struct rte_pmd_cnxk_ipsec_outb_ctx_update_reg ctx</p><h2>Detailed Description</h2>
<p>Outbound IPsec SA</p>
<p>Definition at line <b>333</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t esn_en</h3>
<p>ESN enable</p>
<p>Definition at line <b>338</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ip_id</h3>
<p>IP ID generation type</p>
<p>Definition at line <b>340</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t hard_life_dec</h3>
<p>Hard life enable</p>
<p>Definition at line <b>343</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t soft_life_dec</h3>
<p>Soft life enable</p>
<p>Definition at line <b>345</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_glb_octets</h3>
<p>Count global octets</p>
<p>Definition at line <b>348</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_glb_pkts</h3>
<p>Count global pkts</p>
<p>Definition at line <b>350</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_mib_bytes</h3>
<p>Count bytes</p>
<p>Definition at line <b>352</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t count_mib_pkts</h3>
<p>Count pkts</p>
<p>Definition at line <b>355</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t hw_ctx_off</h3>
<p>HW context offset</p>
<p>Definition at line <b>357</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_id</h3>
<p>Context ID</p>
<p>Definition at line <b>360</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_push_size</h3>
<p>Context push size</p>
<p>Definition at line <b>364</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_hdr_size</h3>
<p>Context header size</p>
<p>Definition at line <b>368</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t aop_valid</h3>
<p>AOP enable</p>
<p>Definition at line <b>370</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ctx_size</h3>
<p>Context size</p>
<p>Definition at line <b>373</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w0</h3>
<p>Word0</p> <h3>uint64_t cookie</h3>
<p>SA cookie</p>
<p>Definition at line <b>383</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w1</h3>
<p>Word1</p> <h3>uint64_t valid</h3>
<p>SA valid</p>
<p>Definition at line <b>392</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t dir</h3>
<p>SA direction</p>
<p>Definition at line <b>394</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipsec_mode</h3>
<p>IPsec mode</p>
<p>Definition at line <b>398</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipsec_protocol</h3>
<p>IPsec protocol</p>
<p>Definition at line <b>400</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t aes_key_len</h3>
<p>AES key length</p>
<p>Definition at line <b>403</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t enc_type</h3>
<p>Encryption algo</p>
<p>Definition at line <b>406</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t life_unit</h3>
<p>Soft life and hard life unit</p>
<p>Definition at line <b>408</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t auth_type</h3>
<p>Authentication algo</p>
<p>Definition at line <b>410</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t encap_type</h3>
<p>Encapsulation type</p>
<p>Definition at line <b>413</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipv4_df_src_or_ipv6_flw_lbl_src</h3>
<p>DF source</p>
<p>Definition at line <b>415</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t dscp_src</h3>
<p>DSCP source</p>
<p>Definition at line <b>417</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t iv_src</h3>
<p>IV source</p>
<p>Definition at line <b>419</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipid_gen</h3>
<p>IPID value in outer header</p>
<p>Definition at line <b>421</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t spi</h3>
<p>SPI</p>
<p>Definition at line <b>428</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w2</h3>
<p>Word 2</p> <h3>uint64_t rsvd8</h3>
<p>Word3</p>
<p>Definition at line <b>434</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t cipher_key[RTE_PMD_CNXK_CTX_MAX_CKEY_LEN]</h3>
<p>Word4 - Word7</p>
<p>Definition at line <b>437</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union <b>rte_pmd_cnxk_ipsec_outb_iv</b> iv</h3>
<p>Word8 - Word9</p>
<p>Definition at line <b>440</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t ipv4_df_or_ipv6_flw_lbl</h3>
<p>Outer header IPv4 DF or IPv6 flow label</p>
<p>Definition at line <b>447</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t dscp</h3>
<p>DSCP for outer header</p>
<p>Definition at line <b>450</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t udp_dst_port</h3>
<p>UDP encapsulation destination port</p>
<p>Definition at line <b>454</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint64_t udp_src_port</h3>
<p>UDP encapsulation source port</p>
<p>Definition at line <b>457</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>union { ... } w10</h3>
<p>Word10</p> <h3>union <b>rte_pmd_cnxk_ipsec_outer_ip_hdr</b> outer_hdr</h3>
<p>Word11 - Word14</p>
<p>Definition at line <b>463</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>uint8_t hmac_opad_ipad[RTE_PMD_CNXK_CTX_MAX_OPAD_IPAD_LEN]</h3>
<p>Word15 - Word30</p>
<p>Definition at line <b>466</b> of file <b>rte_pmd_cnxk.h</b>.</p> <h3>struct <b>rte_pmd_cnxk_ipsec_outb_ctx_update_reg</b> ctx</h3>
<p>Word31 - Word36</p>
<p>Definition at line <b>469</b> of file <b>rte_pmd_cnxk.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
