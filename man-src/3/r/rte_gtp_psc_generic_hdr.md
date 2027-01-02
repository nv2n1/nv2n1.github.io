---
title: "rte_gtp_psc_generic_hdr(3)"
name: "rte_gtp_psc_generic_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gtp_psc_generic_hdr/"
description: "rte_gtp_psc_generic_hdr"
---

<p>rte_gtp_psc_generic_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t ext_hdr_len uint8_t type:4 uint8_t qmp:1 uint8_t pad:3 uint8_t spare:2 uint8_t qfi:6 uint8_t data [0]</p><h2>Detailed Description</h2>
<p>Optional extension for GTP with next_ext set to 0x85 defined based on RFC 38415-g30.</p>
<p>Definition at line <b>65</b> of file <b>rte_gtp.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t ext_hdr_len</h3>
<p>PDU ext hdr len in multiples of 4 bytes</p>
<p>Definition at line <b>66</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t type</h3>
<p>PDU type</p>
<p>Definition at line <b>68</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t qmp</h3>
<p>Qos Monitoring Packet</p>
<p>Definition at line <b>69</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t pad</h3>
<p>type specific pad bits</p>
<p>Definition at line <b>70</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t spare</h3>
<p>type specific spare bits</p>
<p>Definition at line <b>71</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t qfi</h3>
<p>Qos Flow Identifier</p>
<p>Definition at line <b>72</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t data[0]</h3>
<p>variable length data fields</p>
<p>Definition at line <b>80</b> of file <b>rte_gtp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
