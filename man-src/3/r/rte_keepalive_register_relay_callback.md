---
title: "rte_keepalive_register_relay_callback(3)"
name: "rte_keepalive_register_relay_callback"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_keepalive_register_relay_callback/"
description: "rte_keepalive.h"
---

<p>rte_keepalive.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_config.h&gt;
#include &lt;rte_memory.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_KEEPALIVE_MAXCORES RTE_MAX_LCORE</code></pre><h3>Typedefs</h3><pre><code>typedef void(* rte_keepalive_failure_callback_t) (void *data, const int id_core)
typedef void(* rte_keepalive_relay_callback_t) (void *data, const int id_core, enum rte_keepalive_state core_state, uint64_t last_seen)</code></pre><h3>Functions</h3><pre><code>struct rte_keepalive * rte_keepalive_create (rte_keepalive_failure_callback_t callback, void *data)
void rte_keepalive_dispatch_pings (void *ptr_timer, void *ptr_data)
void rte_keepalive_register_core (struct rte_keepalive *keepcfg, const int id_core)
void rte_keepalive_mark_alive (struct rte_keepalive *keepcfg)
void rte_keepalive_mark_sleep (struct rte_keepalive *keepcfg)
void rte_keepalive_register_relay_callback (struct rte_keepalive *keepcfg, rte_keepalive_relay_callback_t callback, void *data)</code></pre><h2>Detailed Description</h2>
<p>DPDK RTE LCore Keepalive Monitor.</p>
<p>Definition in file <b>rte_keepalive.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_KEEPALIVE_MAXCORES RTE_MAX_LCORE</h3>
<p>Number of cores to track.</p>
<p><b>Note</b></p>
<p>Must be larger than the highest core id.</p>
<p>Definition at line <b>24</b> of file <b>rte_keepalive.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> void(* rte_keepalive_failure_callback_t) (void *data, const int id_core)</h3>
<p>Keepalive failure callback.</p>

<p>Receives a data pointer passed to <b>rte_keepalive_create()</b> and the id of the failed core.</p>
<p><b>Parameters</b></p>
<p><i>data</i> Data pointer passed to <b>rte_keepalive_create()</b>
<br/>
<i>id_core</i> ID of the core that has failed</p>
<p>Definition at line <b>45</b> of file <b>rte_keepalive.h</b>.</p> <h3><b>typedef</b> void(* rte_keepalive_relay_callback_t) (void *data, const int id_core, enum rte_keepalive_state core_state, uint64_t last_seen)</h3>
<p>Keepalive relay callback.</p>

<p>Receives a data pointer passed to <b>rte_keepalive_register_relay_callback()</b>, the id of the core for which state is to be forwarded, and details of the current core state.</p>
<p><b>Parameters</b></p>
<p><i>data</i> Data pointer passed to <b>rte_keepalive_register_relay_callback()</b>
<br/>
<i>id_core</i> ID of the core for which state is being reported
<br/>
<i>core_state</i> The current state of the core
<br/>
<i>last_seen</i> Timestamp of when core was last seen alive</p>
<p>Definition at line <b>60</b> of file <b>rte_keepalive.h</b>.</p> <h2>Function Documentation</h2> <h3>struct rte_keepalive * rte_keepalive_create (<b>rte_keepalive_failure_callback_t</b> callback, void * data)</h3>
<p>Initialise keepalive sub-system.</p>
<p><b>Parameters</b></p>
<p><i>callback</i> Function called upon detection of a dead core.
<br/>
<i>data</i> Data pointer to be passed to function callback.</p>
<p><b>Returns</b></p>
<p>Keepalive structure success, NULL on failure.</p> <h3>void rte_keepalive_dispatch_pings (void * ptr_timer, void * ptr_data)</h3>
<p>Checks &amp; handles keepalive state of monitored cores.</p>
<p><b>Parameters</b></p>
<p><i>*ptr_timer</i> Triggering timer (unused)
<br/>
<i>*ptr_data</i> Data pointer (keepalive structure)</p> <h3>void rte_keepalive_register_core (struct rte_keepalive * keepcfg, const int id_core)</h3>
<p>Registers a core for keepalive checks.</p>
<p><b>Parameters</b></p>
<p><i>*keepcfg</i> Keepalive structure pointer
<br/>
<i>id_core</i> ID number of core to register.</p> <h3>void rte_keepalive_mark_alive (struct rte_keepalive * keepcfg)</h3>
<p>Per-core keepalive check.</p>
<p><b>Parameters</b></p>
<p><i>*keepcfg</i> Keepalive structure pointer</p>
<p>This function needs to be called from within the main process loop of the LCore to be checked.</p> <h3>void rte_keepalive_mark_sleep (struct rte_keepalive * keepcfg)</h3>
<p>Per-core sleep-time indication.</p>
<p><b>Parameters</b></p>
<p><i>*keepcfg</i> Keepalive structure pointer</p>
<p>If CPU idling is enabled, this function needs to be called from within the main process loop of the LCore going to sleep, in order to avoid the LCore being mis-detected as dead.</p> <h3>void rte_keepalive_register_relay_callback (struct rte_keepalive * keepcfg, <b>rte_keepalive_relay_callback_t</b> callback, void * data)</h3>
<p>Registers a 'live core' callback.</p>

<p>The complement of the 'dead core' callback. This is called when a core is known to be alive, and is intended for cases when an app needs to know 'liveness' beyond just knowing when a core has died.</p>

<p><b>Parameters</b></p>
<p><i>*keepcfg</i> Keepalive structure pointer
<br/>
<i>callback</i> Function called upon detection of a dead core.
<br/>
<i>data</i> Data pointer to be passed to function callback.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
