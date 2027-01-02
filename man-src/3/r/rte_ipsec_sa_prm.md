---
title: "rte_ipsec_sa_prm(3)"
name: "rte_ipsec_sa_prm"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ipsec_sa_prm/"
description: "rte_ipsec_sa_prm"
---

<p>rte_ipsec_sa_prm</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_ipsec_sa.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t userdata uint64_t flags struct rte_security_ipsec_xform ipsec_xform struct rte_crypto_sym_xform * crypto_xform</p><h2>Detailed Description</h2>
<p>SA initialization parameters.</p>
<p>Definition at line <b>30</b> of file <b>rte_ipsec_sa.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t userdata</h3>
<p>provided and interpreted by user</p>
<p>Definition at line <b>32</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>uint64_t flags</h3>
<p>see RTE_IPSEC_SAFLAG_* below</p>
<p>Definition at line <b>33</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>struct <b>rte_security_ipsec_xform</b> ipsec_xform</h3>
<p>ipsec configuration</p>
<p>Definition at line <b>35</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>struct <b>rte_crypto_sym_xform</b>* crypto_xform</h3>
<p>crypto session configuration</p>
<p>Definition at line <b>37</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>uint8_t hdr_len</h3>
<p>tunnel header len</p>
<p>Definition at line <b>40</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>uint8_t hdr_l3_off</h3>
<p>offset for IPv4/IPv6 header</p>
<p>Definition at line <b>41</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>uint8_t next_proto</h3>
<p>next header protocol</p>
<p>Definition at line <b>42</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>const void* hdr</h3>
<p>tunnel header template</p>
<p>Definition at line <b>43</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>struct { ... } tun</h3>
<p>tunnel mode related parameters</p> <h3>uint8_t proto</h3>
<p>next header protocol</p>
<p>Definition at line <b>46</b> of file <b>rte_ipsec_sa.h</b>.</p> <h3>struct { ... } trs</h3>
<p>transport mode related parameters</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
