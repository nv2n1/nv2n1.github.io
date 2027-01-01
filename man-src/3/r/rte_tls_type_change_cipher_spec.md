---
title: "RTE_TLS_TYPE_CHANGE_CIPHER_SPEC(3)"
name: "rte_tls_type_change_cipher_spec"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tls_type_change_cipher_spec/"
description: "rte_tls.h"
---

<p>rte_tls.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_tls_hdr</p><h3>Macros</h3><pre><code>#define RTE_TLS_TYPE_INVALID 0
#define RTE_TLS_TYPE_CHANGE_CIPHER_SPEC 20
#define RTE_TLS_TYPE_ALERT 21
#define RTE_TLS_TYPE_HANDSHAKE 22
#define RTE_TLS_TYPE_APPDATA 23
#define RTE_TLS_TYPE_HEARTBEAT 24
#define RTE_TLS_TYPE_MAX 255
#define RTE_TLS_VERSION_1_2 0x0303
#define RTE_TLS_VERSION_1_3 0x0304</code></pre><h2>Detailed Description</h2>
<p>Transport layer security (TLS) related defines.</p>
<p>Definition in file <b>rte_tls.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TLS_TYPE_INVALID 0</h3>
<p>Invalid TLS message type.</p>
<p>Definition at line <b>16</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_TYPE_CHANGE_CIPHER_SPEC 20</h3>
<p>Change cipher spec message.</p>
<p>Definition at line <b>17</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_TYPE_ALERT 21</h3>
<p>Alert message.</p>
<p>Definition at line <b>18</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_TYPE_HANDSHAKE 22</h3>
<p>Handshake message for TLS.</p>
<p>Definition at line <b>19</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_TYPE_APPDATA 23</h3>
<p>TLS application data message.</p>
<p>Definition at line <b>20</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_TYPE_HEARTBEAT 24</h3>
<p>TLS 1.3 heartbeat message.</p>
<p>Definition at line <b>21</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_TYPE_MAX 255</h3>
<p>Maximum value as TLS content type.</p>
<p>Definition at line <b>22</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_VERSION_1_2 0x0303</h3>
<p>TLS 1.2 version.</p>
<p>Definition at line <b>24</b> of file <b>rte_tls.h</b>.</p> <h3>#define RTE_TLS_VERSION_1_3 0x0304</h3>
<p>TLS 1.3 version.</p>
<p>Definition at line <b>25</b> of file <b>rte_tls.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
