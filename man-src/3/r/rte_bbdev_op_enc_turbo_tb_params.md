---
title: "rte_bbdev_op_enc_turbo_tb_params(3)"
name: "rte_bbdev_op_enc_turbo_tb_params"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_bbdev_op_enc_turbo_tb_params/"
description: "rte_bbdev_op_enc_turbo_tb_params"
---

<p>rte_bbdev_op_enc_turbo_tb_params</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_bbdev_op.h&gt;</code></pre><h3>Data Fields</h3><p>uint16_t k_neg uint16_t k_pos uint8_t c_neg uint8_t c uint8_t cab uint32_t ea uint32_t eb uint16_t ncb_neg uint16_t ncb_pos uint8_t r</p><h2>Detailed Description</h2>
<p>Turbo encode transport block parameters</p>
<p>Definition at line <b>591</b> of file <b>rte_bbdev_op.h</b>.</p> <h2>Field Documentation</h2> <h3>uint16_t k_neg</h3>
<p>The K- size of the input CB, in bits [40:6144], that is in the Turbo operation when r &lt; C-, as in 3GPP TS 36.212. This size is inclusive of CRC24B, regardless whether it was pre-calculated and appended by the application or not.</p>
<p>Definition at line <b>597</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t k_pos</h3>
<p>The K+ size of the input CB, in bits [40:6144], that is in the Turbo operation when r &gt;= C-, as in 3GPP TS 36.212. This size is inclusive of CRC24B, regardless whether it was pre-calculated and appended by the application or not.</p>
<p>Definition at line <b>603</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t c_neg</h3>
<p>The number of CBs that have K- size, [0:63]</p>
<p>Definition at line <b>605</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t c</h3>
<p>The total number of CBs in the TB, [1:RTE_BBDEV_TURBO_MAX_CODE_BLOCKS]</p>
<p>Definition at line <b>609</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t cab</h3>
<p>The number of CBs that uses Ea before switching to Eb, [0:63]</p>
<p>Definition at line <b>611</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint32_t ea</h3>
<p>The E size of the CB rate matched output to use in the Turbo operation when r &lt; cab</p>
<p>Definition at line <b>615</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint32_t eb</h3>
<p>The E size of the CB rate matched output to use in the Turbo operation when r &gt;= cab</p>
<p>Definition at line <b>619</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t ncb_neg</h3>
<p>The Ncb soft buffer size for the rate matched CB that is used in the Turbo operation when r &lt; C-, [K:3*Kpi]</p>
<p>Definition at line <b>623</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint16_t ncb_pos</h3>
<p>The Ncb soft buffer size for the rate matched CB that is used in the Turbo operation when r &gt;= C-, [K:3*Kpi]</p>
<p>Definition at line <b>627</b> of file <b>rte_bbdev_op.h</b>.</p> <h3>uint8_t r</h3>
<p>The index of the first CB in the inbound mbuf data, default is 0</p>
<p>Definition at line <b>629</b> of file <b>rte_bbdev_op.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
