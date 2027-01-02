---
title: "rte_security_ctx(3)"
name: "rte_security_ctx"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_security_ctx/"
description: "rte_security_ctx"
---

<p>rte_security_ctx</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_security_driver.h&gt;</code></pre><h3>Data Fields</h3><p>void * device const struct rte_security_ops * ops uint32_t flags uint16_t sess_cnt uint16_t macsec_sc_cnt uint16_t macsec_sa_cnt</p><h2>Detailed Description</h2>
<p>Security context for crypto/eth devices</p>

<p>Security instance for each driver to register security operations. The application can get the security context from the crypto/eth device id using the APIs <b>rte_cryptodev_get_sec_ctx()</b>/rte_eth_dev_get_sec_ctx() This structure is used to identify the device(crypto/eth) for which the security operations need to be performed.</p>
<p>Definition at line <b>48</b> of file <b>rte_security_driver.h</b>.</p> <h2>Field Documentation</h2> <h3>void* device</h3>
<p>Crypto/ethernet device attached</p>
<p>Definition at line <b>49</b> of file <b>rte_security_driver.h</b>.</p> <h3>const struct <b>rte_security_ops</b>* ops</h3>
<p>Pointer to security ops for the device</p>
<p>Definition at line <b>51</b> of file <b>rte_security_driver.h</b>.</p> <h3>uint32_t flags</h3>
<p>Flags for security context</p>
<p>Definition at line <b>53</b> of file <b>rte_security_driver.h</b>.</p> <h3>uint16_t sess_cnt</h3>
<p>Number of sessions attached to this context</p>
<p>Definition at line <b>55</b> of file <b>rte_security_driver.h</b>.</p> <h3>uint16_t macsec_sc_cnt</h3>
<p>Number of MACsec SC attached to this context</p>
<p>Definition at line <b>57</b> of file <b>rte_security_driver.h</b>.</p> <h3>uint16_t macsec_sa_cnt</h3>
<p>Number of MACsec SA attached to this context</p>
<p>Definition at line <b>59</b> of file <b>rte_security_driver.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
