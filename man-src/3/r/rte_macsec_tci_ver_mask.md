---
title: "RTE_MACSEC_TCI_VER_MASK(3)"
name: "rte_macsec_tci_ver_mask"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_macsec_tci_ver_mask/"
description: "rte_macsec.h"
---

<p>rte_macsec.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_macsec_hdr struct rte_macsec_sci_hdr</p><h3>Macros</h3><pre><code>#define RTE_MACSEC_TCI_VER_MASK 0x80
#define RTE_MACSEC_TCI_ES 0x40
#define RTE_MACSEC_TCI_SC 0x20
#define RTE_MACSEC_TCI_SCB 0x10
#define RTE_MACSEC_TCI_E 0x08
#define RTE_MACSEC_TCI_C 0x04
#define RTE_MACSEC_AN_MASK 0x03
#define RTE_MACSEC_SCI_LEN 8</code></pre><h2>Detailed Description</h2>
<p>MACsec-related defines</p>
<p>Definition in file <b>rte_macsec.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_MACSEC_TCI_VER_MASK 0x80</h3>
<p>Version mask for MACsec. Should be 0.</p>
<p>Definition at line <b>16</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_TCI_ES 0x40</h3>
<p>Mask for End station (ES) bit - SCI is not valid.</p>
<p>Definition at line <b>17</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_TCI_SC 0x20</h3>
<p>Mask for SCI present bit.</p>
<p>Definition at line <b>18</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_TCI_SCB 0x10</h3>
<p>Mask for EPON single copy broadcast bit.</p>
<p>Definition at line <b>19</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_TCI_E 0x08</h3>
<p>Mask for encrypted user data bit.</p>
<p>Definition at line <b>20</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_TCI_C 0x04</h3>
<p>Mask for changed user data bit (because of encryption).</p>
<p>Definition at line <b>21</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_AN_MASK 0x03</h3>
<p>Association number mask in tci_an.</p>
<p>Definition at line <b>22</b> of file <b>rte_macsec.h</b>.</p> <h3>#define RTE_MACSEC_SCI_LEN 8</h3>
<p>SCI length in MACsec header if present.</p>
<p>Definition at line <b>45</b> of file <b>rte_macsec.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
