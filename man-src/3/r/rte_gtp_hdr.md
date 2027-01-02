---
title: "rte_gtp_hdr(3)"
name: "rte_gtp_hdr"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_gtp_hdr/"
description: "rte_gtp_hdr"
---

<p>rte_gtp_hdr</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_gtp.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t msg_type rte_be16_t plen rte_be32_t teid</p><h2>Detailed Description</h2>
<p>Simplified GTP protocol header. Contains 8-bit header info, 8-bit message type, 16-bit payload length after mandatory header, 32-bit TEID. No optional fields and next extension header.</p>
<p>Definition at line <b>27</b> of file <b>rte_gtp.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t gtp_hdr_info</h3>
<p>GTP header info</p>
<p>Definition at line <b>29</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t pn</h3>
<p>N-PDU Number present bit</p>
<p>Definition at line <b>32</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t s</h3>
<p>Sequence Number Present bit</p>
<p>Definition at line <b>33</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t e</h3>
<p>Extension Present bit</p>
<p>Definition at line <b>34</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t res1</h3>
<p>Reserved</p>
<p>Definition at line <b>35</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t pt</h3>
<p>Protocol Type bit</p>
<p>Definition at line <b>36</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t ver</h3>
<p>Version Number</p>
<p>Definition at line <b>37</b> of file <b>rte_gtp.h</b>.</p> <h3>uint8_t msg_type</h3>
<p>GTP message type</p>
<p>Definition at line <b>48</b> of file <b>rte_gtp.h</b>.</p> <h3><b>rte_be16_t</b> plen</h3>
<p>Total payload length</p>
<p>Definition at line <b>49</b> of file <b>rte_gtp.h</b>.</p> <h3><b>rte_be32_t</b> teid</h3>
<p>Tunnel endpoint ID</p>
<p>Definition at line <b>50</b> of file <b>rte_gtp.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
