---
title: "rte_security_macsec_xform(3)"
name: "rte_security_macsec_xform"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_macsec_xform/"
description: "rte_security_macsec_xform"
---

<p>rte_security_macsec_xform</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security.h&gt;</code></pre><h3>Data Fields</h3><p>enum rte_security_macsec_direction dir enum rte_security_macsec_alg alg uint8_t cipher_off uint64_t sci uint16_t sc_id</p><h2>Detailed Description</h2>
<p>MACsec security session configuration</p>
<p>Definition at line <b>429</b> of file <b>rte_security.h</b>.</p> <h2>Field Documentation</h2> <h3>enum <b>rte_security_macsec_direction</b> dir</h3>
<p>Direction of flow/secure channel</p>
<p>Definition at line <b>431</b> of file <b>rte_security.h</b>.</p> <h3>enum <b>rte_security_macsec_alg</b> alg</h3>
<p>MACsec algorithm to be used</p>
<p>Definition at line <b>433</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t cipher_off</h3>
<p>Cipher offset from start of Ethernet header</p>
<p>Definition at line <b>435</b> of file <b>rte_security.h</b>.</p> <h3>uint64_t sci</h3>
<p>SCI to be used for RX flow identification or to set SCI in packet for TX when send_sci is set</p>
<p>Definition at line <b>440</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t sc_id</h3>
<p>Receive/transmit secure channel ID created by <i>rte_security_macsec_sc_create</i></p>
<p>Definition at line <b>442</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t mtu</h3>
<p>MTU for transmit frame (valid for inline processing)</p>
<p>Definition at line <b>446</b> of file <b>rte_security.h</b>.</p> <h3>uint8_t sectag_off</h3>
<p>Offset to insert sectag from start of ethernet header or from a matching VLAN tag</p>
<p>Definition at line <b>451</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t protect_frames</h3>
<p>Enable MACsec protection of frames</p>
<p>Definition at line <b>453</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t sectag_insert_mode</h3>
<p>Sectag insertion mode If 1, Sectag is inserted at fixed sectag_off set above. If 0, Sectag is inserted at relative sectag_off from a matching VLAN tag set.</p>
<p>Definition at line <b>460</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t icv_include_da_sa</h3>
<p>ICV includes source and destination MAC addresses</p>
<p>Definition at line <b>462</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t ctrl_port_enable</h3>
<p>Control port is enabled</p>
<p>Definition at line <b>464</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t sectag_version</h3>
<p>Version of MACsec header. Should be 0</p>
<p>Definition at line <b>466</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t end_station</h3>
<p>Enable end station. SCI is not valid</p>
<p>Definition at line <b>468</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t send_sci</h3>
<p>Send SCI along with sectag</p>
<p>Definition at line <b>470</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t scb</h3>
<p>enable secure channel support EPON - single copy broadcast</p>
<p>Definition at line <b>472</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t encrypt</h3>
<p>Enable packet encryption and set RTE_MACSEC_TCI_C and RTE_MACSEC_TCI_E in sectag</p>
<p>Definition at line <b>477</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t reserved</h3>
<p>Reserved bitfields for future</p>
<p>Definition at line <b>479</b> of file <b>rte_security.h</b>.</p> <h3>uint32_t replay_win_sz</h3>
<p>Replay Window size to be supported</p>
<p>Definition at line <b>483</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t validate_frames</h3>
<p>Set bits as per RTE_SECURITY_MACSEC_VALIDATE_*</p>
<p>Definition at line <b>485</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t preserve_sectag</h3>
<p>Do not strip SecTAG after processing</p>
<p>Definition at line <b>491</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t preserve_icv</h3>
<p>Do not strip ICV from the packet after processing</p>
<p>Definition at line <b>493</b> of file <b>rte_security.h</b>.</p> <h3>uint16_t replay_protect</h3>
<p>Enable anti-replay protection</p>
<p>Definition at line <b>495</b> of file <b>rte_security.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
