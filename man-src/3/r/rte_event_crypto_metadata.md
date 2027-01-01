---
title: "rte_event_crypto_metadata(3)"
name: "rte_event_crypto_metadata"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_event_crypto_metadata/"
description: "rte_event_crypto_metadata"
---

<p>rte_event_crypto_metadata</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_event_crypto_adapter.h&gt;</code></pre><h3>Data Fields</h3><p>struct rte_event_crypto_request request_info struct rte_event response_info</p><h2>Detailed Description</h2>
<p>Crypto event metadata structure will be filled by application to provide crypto request and event response information.</p>

<p>If crypto events are enqueued using a HW mechanism, the cryptodev PMD will use the event response information to set up the event that is enqueued back to eventdev after completion of the crypto operation. If the transfer is done by SW, event response information will be used by the adapter.</p>
<p>Definition at line <b>228</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h2>Field Documentation</h2> <h3>struct <b>rte_event_crypto_request</b> request_info</h3>
<p>Request information to be filled in by application for RTE_EVENT_CRYPTO_ADAPTER_OP_FORWARD mode. First 8 bytes of request_info is reserved for response_info.</p>
<p>Definition at line <b>229</b> of file <b>rte_event_crypto_adapter.h</b>.</p> <h3>struct <b>rte_event</b> response_info</h3>
<p>Response information to be filled in by application for RTE_EVENT_CRYPTO_ADAPTER_OP_NEW and RTE_EVENT_CRYPTO_ADAPTER_OP_FORWARD mode.</p>
<p>Definition at line <b>234</b> of file <b>rte_event_crypto_adapter.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
