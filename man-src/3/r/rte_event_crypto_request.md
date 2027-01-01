---
title: "rte_event_crypto_request(3)"
name: "rte_event_crypto_request"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_request/"
description: "rte_event_crypto_request"
---

<p>rte_event_crypto_request</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_crypto_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>uint8_t resv [8] uint16_t cdev_id uint16_t queue_pair_id uint32_t resv1</p><h2>Detailed Description</h2>
<p>Crypto event request structure will be filled by application to provide event request information to the adapter.</p>
<p>Definition at line <b>204</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>uint8_t resv[8]</h3>
<p>Overlaps with first 8 bytes of struct <b>rte_event</b> that encode the response event information. Application is expected to fill in struct <b>rte_event</b> response_info.</p>
<p>Definition at line <b>205</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint16_t cdev_id</h3>
<p>cryptodev ID to be used</p>
<p>Definition at line <b>210</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint16_t queue_pair_id</h3>
<p>cryptodev queue pair ID to be used</p>
<p>Definition at line <b>212</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>uint32_t resv1</h3>
<p>Reserved bits</p>
<p>Definition at line <b>214</b> of file <b>rte_event_crypto_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
