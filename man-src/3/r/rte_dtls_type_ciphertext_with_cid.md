---
title: "RTE_DTLS_TYPE_CIPHERTEXT_WITH_CID(3)"
name: "rte_dtls_type_ciphertext_with_cid"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_dtls_type_ciphertext_with_cid/"
description: "rte_dtls.h"
---

<p>rte_dtls.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_byteorder.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_dtls_hdr</p><h3>Macros</h3><pre><code>#define RTE_DTLS_TYPE_INVALID 0
#define RTE_DTLS_TYPE_CHANGE_CIPHER_SPEC 20
#define RTE_DTLS_TYPE_ALERT 21
#define RTE_DTLS_TYPE_HANDSHAKE 22
#define RTE_DTLS_TYPE_APPDATA 23
#define RTE_DTLS_TYPE_HEARTBEAT 24
#define RTE_DTLS_TYPE_CIPHERTEXT_WITH_CID 25
#define RTE_DTLS_TYPE_ACK 26
#define RTE_DTLS_TYPE_MAX 255
#define RTE_DTLS_VERSION_1_2 0xFEFD
#define RTE_DTLS_VERSION_1_3 0xFEFC</code></pre><h2>Detailed Description</h2>
<p>Datagram transport layer security (DTLS) related defines.</p>
<p>Definition in file <b>rte_dtls.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_DTLS_TYPE_INVALID 0</h3>
<p>Invalid DTLS message type.</p>
<p>Definition at line <b>16</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_CHANGE_CIPHER_SPEC 20</h3>
<p>Change cipher spec message.</p>
<p>Definition at line <b>17</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_ALERT 21</h3>
<p>Alert message.</p>
<p>Definition at line <b>18</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_HANDSHAKE 22</h3>
<p>Handshake message for DTLS.</p>
<p>Definition at line <b>19</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_APPDATA 23</h3>
<p>DTLS application data message.</p>
<p>Definition at line <b>20</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_HEARTBEAT 24</h3>
<p>DTLS 1.3 heartbeat message.</p>
<p>Definition at line <b>21</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_CIPHERTEXT_WITH_CID 25</h3>
<p>DTLS 1.3 ciphertext with CID message.</p>
<p>Definition at line <b>22</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_ACK 26</h3>
<p>DTLS 1.3 ACK message.</p>
<p>Definition at line <b>23</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_TYPE_MAX 255</h3>
<p>Maximum value as DTLS content type.</p>
<p>Definition at line <b>24</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_VERSION_1_2 0xFEFD</h3>
<p>DTLS 1.2 version. 1's complement of 1.2.</p>
<p>Definition at line <b>26</b> of file <b>rte_dtls.h</b>.</p> <h3>#define RTE_DTLS_VERSION_1_3 0xFEFC</h3>
<p>DTLS 1.3 version. 1's complement of 1.3.</p>
<p>Definition at line <b>27</b> of file <b>rte_dtls.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
