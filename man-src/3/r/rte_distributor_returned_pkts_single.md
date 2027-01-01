---
title: "rte_distributor_returned_pkts_single(3)"
name: "rte_distributor_returned_pkts_single"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_distributor_returned_pkts_single/"
description: "rte_distributor_single.h"
---

<p>rte_distributor_single.h</p> <h2>SYNOPSIS</h2>
<h3>Macros</h3><pre><code>#define RTE_DISTRIBUTOR_NAMESIZE 32</code></pre><h3>Functions</h3><pre><code>struct rte_distributor_single * rte_distributor_create_single (const char *name, unsigned int socket_id, unsigned int num_workers)
int rte_distributor_process_single (struct rte_distributor_single *d, struct rte_mbuf **mbufs, unsigned int num_mbufs)
int rte_distributor_returned_pkts_single (struct rte_distributor_single *d, struct rte_mbuf **mbufs, unsigned int max_mbufs)
int rte_distributor_flush_single (struct rte_distributor_single *d)
void rte_distributor_clear_returns_single (struct rte_distributor_single *d)
struct rte_mbuf * rte_distributor_get_pkt_single (struct rte_distributor_single *d, unsigned int worker_id, struct rte_mbuf *oldpkt)
int rte_distributor_return_pkt_single (struct rte_distributor_single *d, unsigned int worker_id, struct rte_mbuf *mbuf)
void rte_distributor_request_pkt_single (struct rte_distributor_single *d, unsigned int worker_id, struct rte_mbuf *oldpkt)
struct rte_mbuf * rte_distributor_poll_pkt_single (struct rte_distributor_single *d, unsigned int worker_id)</code></pre><h2>Detailed Description</h2>
<p>RTE distributor</p>

<p>The distributor is a component which is designed to pass packets one-at-a-time to workers, with dynamic load balancing.</p>
<p>Definition in file <b>rte_distributor_single.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_DISTRIBUTOR_NAMESIZE 32</h3>
<p>Length of name for instance</p>
<p>Definition at line <b>20</b> of file <b>rte_distributor_single.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_distributor_single * rte_distributor_create_single (const char * name, unsigned int socket_id, unsigned int num_workers)</h3>
<p>Function to create a new distributor instance</p>

<p>Reserves the memory needed for the distributor operation and initializes the distributor to work with the configured number of workers.</p>

<p><b>Parameters</b></p>
<p><i>name</i> The name to be given to the distributor instance.
<br/>
<i>socket_id</i> The NUMA node on which the memory is to be allocated
<br/>
<i>num_workers</i> The maximum number of workers that will request packets from this distributor</p>
<p><b>Returns</b></p>
<p>The newly created distributor instance</p> <h3>int rte_distributor_process_single (struct rte_distributor_single * d, struct <b>rte_mbuf</b> ** mbufs, unsigned int num_mbufs)</h3>
<p>Process a set of packets by distributing them among workers that request packets. The distributor will ensure that no two packets that have the same flow id, or tag, in the mbuf will be processed at the same time.</p>

<p>The user is advocated to set tag for each mbuf before calling this function. If user doesn't set the tag, the tag value can be various values depending on driver implementation and configuration.</p>

<p>This is not multi-thread safe and should only be called on a single lcore.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used
<br/>
<i>mbufs</i> The mbufs to be distributed
<br/>
<i>num_mbufs</i> The number of mbufs in the mbufs array</p>
<p><b>Returns</b></p>
<p>The number of mbufs processed.</p> <h3>int rte_distributor_returned_pkts_single (struct rte_distributor_single * d, struct <b>rte_mbuf</b> ** mbufs, unsigned int max_mbufs)</h3>
<p>Get a set of mbufs that have been returned to the distributor by workers</p>

<p>This should only be called on the same lcore as <b>rte_distributor_process()</b></p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used
<br/>
<i>mbufs</i> The mbufs pointer array to be filled in
<br/>
<i>max_mbufs</i> The size of the mbufs array</p>
<p><b>Returns</b></p>
<p>The number of mbufs returned in the mbufs array.</p> <h3>int rte_distributor_flush_single (struct rte_distributor_single * d)</h3>
<p>Flush the distributor component, so that there are no in-flight or backlogged packets awaiting processing</p>

<p>This should only be called on the same lcore as <b>rte_distributor_process()</b></p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used</p>
<p><b>Returns</b></p>
<p>The number of queued/in-flight packets that were completed by this call.</p> <h3>void rte_distributor_clear_returns_single (struct rte_distributor_single * d)</h3>
<p>Clears the array of returned packets used as the source for the <b>rte_distributor_returned_pkts()</b> API call.</p>

<p>This should only be called on the same lcore as <b>rte_distributor_process()</b></p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used</p> <h3>struct <b>rte_mbuf</b> * rte_distributor_get_pkt_single (struct rte_distributor_single * d, unsigned int worker_id, struct <b>rte_mbuf</b> * oldpkt)</h3>
<p>API called by a worker to get a new packet to process. Any previous packet given to the worker is assumed to have completed processing, and may be optionally returned to the distributor via the oldpkt parameter.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used
<br/>
<i>worker_id</i> The worker instance number to use - must be less that num_workers passed at distributor creation time.
<br/>
<i>oldpkt</i> The previous packet, if any, being processed by the worker</p>
<p><b>Returns</b></p>
<p>A new packet to be processed by the worker thread.</p> <h3>int rte_distributor_return_pkt_single (struct rte_distributor_single * d, unsigned int worker_id, struct <b>rte_mbuf</b> * mbuf)</h3>
<p>API called by a worker to return a completed packet without requesting a new packet, for example, because a worker thread is shutting down</p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used
<br/>
<i>worker_id</i> The worker instance number to use - must be less that num_workers passed at distributor creation time.
<br/>
<i>mbuf</i> The previous packet being processed by the worker</p> <h3>void rte_distributor_request_pkt_single (struct rte_distributor_single * d, unsigned int worker_id, struct <b>rte_mbuf</b> * oldpkt)</h3>
<p>API called by a worker to request a new packet to process. Any previous packet given to the worker is assumed to have completed processing, and may be optionally returned to the distributor via the oldpkt parameter. Unlike <b>rte_distributor_get_pkt()</b>, this function does not wait for a new packet to be provided by the distributor.</p>

<p>NOTE: after calling this function, <b>rte_distributor_poll_pkt()</b> should be used to poll for the packet requested. The <b>rte_distributor_get_pkt()</b> API should <i>not</i> be used to try and retrieve the new packet.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used
<br/>
<i>worker_id</i> The worker instance number to use - must be less that num_workers passed at distributor creation time.
<br/>
<i>oldpkt</i> The previous packet, if any, being processed by the worker</p> <h3>struct <b>rte_mbuf</b> * rte_distributor_poll_pkt_single (struct rte_distributor_single * d, unsigned int worker_id)</h3>
<p>API called by a worker to check for a new packet that was previously requested by a call to <b>rte_distributor_request_pkt()</b>. It does not wait for the new packet to be available, but returns NULL if the request has not yet been fulfilled by the distributor.</p>

<p><b>Parameters</b></p>
<p><i>d</i> The distributor instance to be used
<br/>
<i>worker_id</i> The worker instance number to use - must be less that num_workers passed at distributor creation time.</p>
<p><b>Returns</b></p>
<p>A new packet to be processed by the worker thread, or NULL if no packet is yet available.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
