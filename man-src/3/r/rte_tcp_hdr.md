---
title: "rte_tcp_hdr(3)"
name: "rte_tcp_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_tcp_hdr/"
description: "rte_tcp_hdr"
---

<p>rte_tcp_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_tcp.h&gt;</code></pre><h3>Data Fields</h3><p>rte_be16_t src_port rte_be16_t dst_port rte_be32_t sent_seq rte_be32_t recv_ack uint8_t data_off uint8_t tcp_flags rte_be16_t rx_win rte_be16_t cksum rte_be16_t tcp_urp</p><h2>Detailed Description</h2>
<p>TCP Header</p>
<p>Definition at line <b>24</b> of file <b>rte_tcp.h</b>.</p> <h2>Field Documentation</h2> <h3><b>rte_be16_t</b> src_port</h3>
<p>TCP source port.</p>
<p>Definition at line <b>25</b> of file <b>rte_tcp.h</b>.</p> <h3><b>rte_be16_t</b> dst_port</h3>
<p>TCP destination port.</p>
<p>Definition at line <b>26</b> of file <b>rte_tcp.h</b>.</p> <h3><b>rte_be32_t</b> sent_seq</h3>
<p>TX data sequence number.</p>
<p>Definition at line <b>27</b> of file <b>rte_tcp.h</b>.</p> <h3><b>rte_be32_t</b> recv_ack</h3>
<p>RX data acknowledgment sequence number.</p>
<p>Definition at line <b>28</b> of file <b>rte_tcp.h</b>.</p> <h3>uint8_t data_off</h3>
<p>Data offset.</p>
<p>Definition at line <b>29</b> of file <b>rte_tcp.h</b>.</p> <h3>uint8_t tcp_flags</h3>
<p>TCP flags</p>
<p>Definition at line <b>30</b> of file <b>rte_tcp.h</b>.</p> <h3><b>rte_be16_t</b> rx_win</h3>
<p>RX flow control window.</p>
<p>Definition at line <b>31</b> of file <b>rte_tcp.h</b>.</p> <h3><b>rte_be16_t</b> cksum</h3>
<p>TCP checksum.</p>
<p>Definition at line <b>32</b> of file <b>rte_tcp.h</b>.</p> <h3><b>rte_be16_t</b> tcp_urp</h3>
<p>TCP urgent pointer, if any.</p>
<p>Definition at line <b>33</b> of file <b>rte_tcp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
