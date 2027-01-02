---
title: "rte_ib_bth(3)"
name: "rte_ib_bth"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ib_bth/"
description: "rte_ib_bth"
---

<p>rte_ib_bth</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ib.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t opcode uint8_t tver:4 uint8_t padcnt:2 uint8_t m:1 uint8_t se:1 rte_be16_t pkey uint8_t rsvd0:6 uint8_t b:1 uint8_t f:1 uint8_t dst_qp [3] uint8_t rsvd1:7 uint8_t a:1 uint8_t psn [3]</p><h2>Detailed Description</h2>
<p>InfiniBand Base Transport Header according to IB Specification Vol 1-Release-1.4.</p>
<p>Definition at line <b>25</b> of file <b>rte_ib.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t opcode</h3>
<p>Opcode.</p>
<p>Definition at line <b>26</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t tver</h3>
<p>Transport Header Version.</p>
<p>Definition at line <b>28</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t padcnt</h3>
<p>Pad Count.</p>
<p>Definition at line <b>29</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t m</h3>
<p>MigReq.</p>
<p>Definition at line <b>30</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t se</h3>
<p>Solicited Event.</p>
<p>Definition at line <b>31</b> of file <b>rte_ib.h</b>.</p> <h3><b>rte_be16_t</b> pkey</h3>
<p>Partition key.</p>
<p>Definition at line <b>38</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t rsvd0</h3>
<p>Reserved.</p>
<p>Definition at line <b>40</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t b</h3>
<p>BECN.</p>
<p>Definition at line <b>41</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t f</h3>
<p>FECN.</p>
<p>Definition at line <b>42</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t dst_qp[3]</h3>
<p>Destination QP</p>
<p>Definition at line <b>48</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t rsvd1</h3>
<p>Reserved.</p>
<p>Definition at line <b>50</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t a</h3>
<p>Acknowledge Request.</p>
<p>Definition at line <b>51</b> of file <b>rte_ib.h</b>.</p> <h3>uint8_t psn[3]</h3>
<p>Packet Sequence Number</p>
<p>Definition at line <b>56</b> of file <b>rte_ib.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
