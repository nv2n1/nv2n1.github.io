---
title: "rte_mcfg_get_single_file_segments(3)"
name: "rte_mcfg_get_single_file_segments"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mcfg_get_single_file_segments/"
description: "rte_eal_memconfig.h"
---

<p>rte_eal_memconfig.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdbool.h&gt;
#include &lt;rte_rwlock.h&gt;
#include &lt;rte_spinlock.h&gt;</code></pre><h3>Functions</h3><pre><code>__rte_internal rte_rwlock_t * rte_mcfg_mem_get_lock (void)
void rte_mcfg_mem_read_lock (void)
void rte_mcfg_mem_read_unlock (void)
void rte_mcfg_mem_write_lock (void)
void rte_mcfg_mem_write_unlock (void)
void rte_mcfg_tailq_read_lock (void)
void rte_mcfg_tailq_read_unlock (void)
void rte_mcfg_tailq_write_lock (void)
void rte_mcfg_tailq_write_unlock (void)
void rte_mcfg_mempool_read_lock (void)
void rte_mcfg_mempool_read_unlock (void)
void rte_mcfg_mempool_write_lock (void)
void rte_mcfg_mempool_write_unlock (void)
void rte_mcfg_timer_lock (void)
void rte_mcfg_timer_unlock (void)
bool rte_mcfg_get_single_file_segments (void)</code></pre><h2>Detailed Description</h2>
<p>This API allows access to EAL shared memory configuration through an API.</p>
<p>Definition in file <b>rte_eal_memconfig.h</b>.</p> <h2>Function Documentation</h2> <h3>__rte_internal rte_rwlock_t * rte_mcfg_mem_get_lock (void )</h3>
<p>Internal helpers used for lock annotations.</p> <h3>void rte_mcfg_mem_read_lock (void )</h3>
<p>Lock the internal EAL shared memory configuration for shared access.</p> <h3>void rte_mcfg_mem_read_unlock (void )</h3>
<p>Unlock the internal EAL shared memory configuration for shared access.</p> <h3>void rte_mcfg_mem_write_lock (void )</h3>
<p>Lock the internal EAL shared memory configuration for exclusive access.</p> <h3>void rte_mcfg_mem_write_unlock (void )</h3>
<p>Unlock the internal EAL shared memory configuration for exclusive access.</p> <h3>void rte_mcfg_tailq_read_lock (void )</h3>
<p>Lock the internal EAL TAILQ list for shared access.</p> <h3>void rte_mcfg_tailq_read_unlock (void )</h3>
<p>Unlock the internal EAL TAILQ list for shared access.</p> <h3>void rte_mcfg_tailq_write_lock (void )</h3>
<p>Lock the internal EAL TAILQ list for exclusive access.</p> <h3>void rte_mcfg_tailq_write_unlock (void )</h3>
<p>Unlock the internal EAL TAILQ list for exclusive access.</p> <h3>void rte_mcfg_mempool_read_lock (void )</h3>
<p>Lock the internal EAL Mempool list for shared access.</p> <h3>void rte_mcfg_mempool_read_unlock (void )</h3>
<p>Unlock the internal EAL Mempool list for shared access.</p> <h3>void rte_mcfg_mempool_write_lock (void )</h3>
<p>Lock the internal EAL Mempool list for exclusive access.</p> <h3>void rte_mcfg_mempool_write_unlock (void )</h3>
<p>Unlock the internal EAL Mempool list for exclusive access.</p> <h3>void rte_mcfg_timer_lock (void )</h3>
<p>Lock the internal EAL Timer Library lock for exclusive access.</p> <h3>void rte_mcfg_timer_unlock (void )</h3>
<p>Unlock the internal EAL Timer Library lock for exclusive access.</p> <h3>bool rte_mcfg_get_single_file_segments (void )</h3>
<p>If true, pages are put in single files (per memseg list), as opposed to creating a file per page.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
