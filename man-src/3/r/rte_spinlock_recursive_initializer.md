---
title: "RTE_SPINLOCK_RECURSIVE_INITIALIZER(3)"
name: "rte_spinlock_recursive_initializer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_spinlock_recursive_initializer/"
description: "rte_spinlock.h"
---

<p>rte_spinlock.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_lcore.h&gt;
#include &lt;rte_lock_annotations.h&gt;
#include &lt;rte_pause.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_spinlock_t struct rte_spinlock_recursive_t</p><h3>Macros</h3><pre><code>#define RTE_SPINLOCK_INITIALIZER { 0 }
#define RTE_SPINLOCK_RECURSIVE_INITIALIZER {RTE_SPINLOCK_INITIALIZER, -1, 0}</code></pre><h3>Functions</h3><pre><code>static void rte_spinlock_init (rte_spinlock_t *sl)
static void rte_spinlock_lock (rte_spinlock_t *sl)
static void rte_spinlock_unlock (rte_spinlock_t *sl)
static __rte_warn_unused_result int rte_spinlock_trylock (rte_spinlock_t *sl) sl)
static int rte_spinlock_is_locked (rte_spinlock_t *sl)
static int rte_tm_supported (void)
static void rte_spinlock_lock_tm (rte_spinlock_t *sl)
static void rte_spinlock_unlock_tm (rte_spinlock_t *sl)
static __rte_warn_unused_result int rte_spinlock_trylock_tm (rte_spinlock_t *sl) sl)
static void rte_spinlock_recursive_init (rte_spinlock_recursive_t *slr)
static void rte_spinlock_recursive_lock (rte_spinlock_recursive_t *slr) __rte_no_thread_safety_analysis
static void rte_spinlock_recursive_unlock (rte_spinlock_recursive_t *slr) __rte_no_thread_safety_analysis
static __rte_warn_unused_result int rte_spinlock_recursive_trylock (rte_spinlock_recursive_t *slr) __rte_no_thread_safety_analysis
static void rte_spinlock_recursive_lock_tm (rte_spinlock_recursive_t *slr)
static void rte_spinlock_recursive_unlock_tm (rte_spinlock_recursive_t *slr)
static __rte_warn_unused_result int rte_spinlock_recursive_trylock_tm (rte_spinlock_recursive_t *slr)</code></pre><h2>Detailed Description</h2>
<p>DPDK spinlocks</p>

<p>This is an API for spinlocks. This kind of lock simply waits in a loop repeatedly checking until the lock becomes available.</p>

<p>Some functions may have an architecture-specific implementation if RTE_FORCE_INTRINSICS is disabled. The hardware transactional memory (lock elision) functions have _tm suffix and are implemented in architecture-specific files.</p>

<p>All locks must be initialised before use, and only initialised once.</p>
<p>Definition in file <b>rte_spinlock.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_SPINLOCK_INITIALIZER { 0 }</h3>
<p>A static spinlock initializer.</p>
<p>Definition at line <b>46</b> of file <b>rte_spinlock.h</b>.</p> <h3>#define RTE_SPINLOCK_RECURSIVE_INITIALIZER {<b>RTE_SPINLOCK_INITIALIZER</b>, -1, 0}</h3>
<p>A static recursive spinlock initializer.</p>
<p>Definition at line <b>211</b> of file <b>rte_spinlock.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_spinlock_init (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Initialize the spinlock to an unlocked state.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p>
<p>Definition at line <b>55</b> of file <b>rte_spinlock.h</b>.</p> <h3>void rte_spinlock_lock (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Take the spinlock.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p> <h3>void rte_spinlock_unlock (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Release the spinlock.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p> <h3><b>__rte_warn_unused_result</b> int rte_spinlock_trylock (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Try to take the lock.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is successfully taken; 0 otherwise.</p> <h3>int rte_spinlock_is_locked (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Test if the lock is taken.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is currently taken; 0 otherwise.</p>
<p>Definition at line <b>137</b> of file <b>rte_spinlock.h</b>.</p> <h3>int rte_tm_supported (void ) [inline], [static]</h3>
<p>Test if hardware transactional memory (lock elision) is supported</p>

<p><b>Returns</b></p>
<p>1 if the hardware transactional memory is supported; 0 otherwise.</p> <h3>void rte_spinlock_lock_tm (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Try to execute critical section in a hardware memory transaction, if it fails or not available take the spinlock.</p>

<p>NOTE: An attempt to perform a HW I/O operation inside a hardware memory transaction always aborts the transaction since the CPU is not able to roll-back should the transaction fail. Therefore, hardware transactional locks are not advised to be used around <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p> <h3>void rte_spinlock_unlock_tm (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Commit hardware memory transaction or release the spinlock if the spinlock is used as a fall-back</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p> <h3><b>__rte_warn_unused_result</b> int rte_spinlock_trylock_tm (<b>rte_spinlock_t</b> * sl) [inline], [static]</h3>
<p>Try to execute critical section in a hardware memory transaction, if it fails or not available try to take the lock.</p>

<p>NOTE: An attempt to perform a HW I/O operation inside a hardware memory transaction always aborts the transaction since the CPU is not able to roll-back should the transaction fail. Therefore, hardware transactional locks are not advised to be used around <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>sl</i> A pointer to the spinlock.</p>
<p><b>Returns</b></p>
<p>1 if the hardware memory transaction is successfully started or lock is successfully taken; 0 otherwise.</p> <h3>void rte_spinlock_recursive_init (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Initialize the recursive spinlock to an unlocked state.</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p>
<p>Definition at line <b>219</b> of file <b>rte_spinlock.h</b>.</p> <h3>void rte_spinlock_recursive_lock (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Take the recursive spinlock.</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p>
<p>Definition at line <b>232</b> of file <b>rte_spinlock.h</b>.</p> <h3>void rte_spinlock_recursive_unlock (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Release the recursive spinlock.</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p>
<p>Definition at line <b>249</b> of file <b>rte_spinlock.h</b>.</p> <h3><b>__rte_warn_unused_result</b> int rte_spinlock_recursive_trylock (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Try to take the recursive lock.</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is successfully taken; 0 otherwise.</p>
<p>Definition at line <b>267</b> of file <b>rte_spinlock.h</b>.</p> <h3>void rte_spinlock_recursive_lock_tm (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Try to execute critical section in a hardware memory transaction, if it fails or not available take the recursive spinlocks</p>

<p>NOTE: An attempt to perform a HW I/O operation inside a hardware memory transaction always aborts the transaction since the CPU is not able to roll-back should the transaction fail. Therefore, hardware transactional locks are not advised to be used around <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p> <h3>void rte_spinlock_recursive_unlock_tm (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Commit hardware memory transaction or release the recursive spinlock if the recursive spinlock is used as a fall-back</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p> <h3><b>__rte_warn_unused_result</b> int rte_spinlock_recursive_trylock_tm (<b>rte_spinlock_recursive_t</b> * slr) [inline], [static]</h3>
<p>Try to execute critical section in a hardware memory transaction, if it fails or not available try to take the recursive lock</p>

<p>NOTE: An attempt to perform a HW I/O operation inside a hardware memory transaction always aborts the transaction since the CPU is not able to roll-back should the transaction fail. Therefore, hardware transactional locks are not advised to be used around <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>slr</i> A pointer to the recursive spinlock.</p>
<p><b>Returns</b></p>
<p>1 if the hardware memory transaction is successfully started or lock is successfully taken; 0 otherwise.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
