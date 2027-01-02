---
title: "rte_rwlock_write_is_locked(3)"
name: "rte_rwlock_write_is_locked"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_rwlock_write_is_locked/"
description: "rte_rwlock.h"
---

<p>rte_rwlock.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;errno.h&gt;
#include &lt;stdbool.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_lock_annotations.h&gt;
#include &lt;rte_pause.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Macros</h3><pre><code>#define RTE_RWLOCK_WAIT 0x1 /* Writer is waiting */
#define RTE_RWLOCK_INITIALIZER { 0 }</code></pre><h3>Functions</h3><pre><code>static void rte_rwlock_init (rte_rwlock_t *rwl)
static void rte_rwlock_read_lock (rte_rwlock_t *rwl) __rte_no_thread_safety_analysis
static int rte_rwlock_read_trylock (rte_rwlock_t *rwl) rwl) __rte_no_thread_safety_analysis
static void rte_rwlock_read_unlock (rte_rwlock_t *rwl) __rte_no_thread_safety_analysis
static int rte_rwlock_write_trylock (rte_rwlock_t *rwl) rwl) __rte_no_thread_safety_analysis
static void rte_rwlock_write_lock (rte_rwlock_t *rwl) __rte_no_thread_safety_analysis
static void rte_rwlock_write_unlock (rte_rwlock_t *rwl) __rte_no_thread_safety_analysis
static int rte_rwlock_write_is_locked (rte_rwlock_t *rwl)
static void rte_rwlock_read_lock_tm (rte_rwlock_t *rwl)
static void rte_rwlock_read_unlock_tm (rte_rwlock_t *rwl)
static void rte_rwlock_write_lock_tm (rte_rwlock_t *rwl)
static void rte_rwlock_write_unlock_tm (rte_rwlock_t *rwl)</code></pre><h2>Detailed Description</h2>
<p>RTE Read-Write Locks</p>

<p>This file defines an API for read-write locks. The lock is used to protect data that allows multiple readers in parallel, but only one writer. All readers are blocked until the writer is finished writing.</p>

<p>This version does not give preference to readers or writers and does not starve either readers or writers.</p>

<p>See also: https://locklessinc.com/articles/locks/</p>
<p>Definition in file <b>rte_rwlock.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_RWLOCK_WAIT 0x1 /* Writer is waiting */</h3>
<p>The rte_rwlock_t type.</p>

<p>Readers increment the counter by RTE_RWLOCK_READ (4) Writers set the RTE_RWLOCK_WRITE bit when lock is held and set the RTE_RWLOCK_WAIT bit while waiting.</p>

<p>31 2 1 0 +-------------------+-+-+ | readers | | | +-------------------+-+-+ ^ ^ | | WRITE: lock held ----/ | WAIT: writer pending --/</p>
<p>Definition at line <b>55</b> of file <b>rte_rwlock.h</b>.</p> <h3>#define RTE_RWLOCK_INITIALIZER { 0 }</h3>
<p>A static rwlock initializer.</p>
<p>Definition at line <b>68</b> of file <b>rte_rwlock.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_rwlock_init (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Initialize the rwlock to an unlocked state.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to the rwlock structure.</p>
<p>Definition at line <b>77</b> of file <b>rte_rwlock.h</b>.</p> <h3>void rte_rwlock_read_lock (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Take a read lock. Loop until the lock is held.</p>

<p><b>Note</b></p>
<p>The RW lock isn't recursive, so calling this function on the same lock twice without releasing it could potentially result in a deadlock scenario when a write lock is involved.</p>
<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p>
<p>Definition at line <b>93</b> of file <b>rte_rwlock.h</b>.</p> <h3>int rte_rwlock_read_trylock (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Try to take a read lock.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p>
<p><b>Returns</b></p> <ul> <li>zero if the lock is successfully taken</li> <li>-EBUSY if lock could not be acquired for reading because a writer holds the lock</li>
</ul> <p>Definition at line <b>130</b> of file <b>rte_rwlock.h</b>.</p> <h3>void rte_rwlock_read_unlock (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Release a read lock.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to the rwlock structure.</p>
<p>Definition at line <b>163</b> of file <b>rte_rwlock.h</b>.</p> <h3>int rte_rwlock_write_trylock (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Try to take a write lock.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p>
<p><b>Returns</b></p> <ul> <li>zero if the lock is successfully taken</li> <li>-EBUSY if lock could not be acquired for writing because it was already locked for reading or writing</li>
</ul> <p>Definition at line <b>181</b> of file <b>rte_rwlock.h</b>.</p> <h3>void rte_rwlock_write_lock (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Take a write lock. Loop until the lock is held.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p>
<p>Definition at line <b>203</b> of file <b>rte_rwlock.h</b>.</p> <h3>void rte_rwlock_write_unlock (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Release a write lock.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p>
<p>Definition at line <b>241</b> of file <b>rte_rwlock.h</b>.</p> <h3>int rte_rwlock_write_is_locked (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Test if the write lock is taken.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p>
<p><b>Returns</b></p>
<p>1 if the write lock is currently taken; 0 otherwise.</p>
<p>Definition at line <b>257</b> of file <b>rte_rwlock.h</b>.</p> <h3>void rte_rwlock_read_lock_tm (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Try to execute critical section in a hardware memory transaction, if it fails or not available take a read lock</p>

<p>NOTE: An attempt to perform a HW I/O operation inside a hardware memory transaction always aborts the transaction since the CPU is not able to roll-back should the transaction fail. Therefore, hardware transactional locks are not advised to be used around <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p> <h3>void rte_rwlock_read_unlock_tm (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Commit hardware memory transaction or release the read lock if the lock is used as a fall-back</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to the rwlock structure.</p> <h3>void rte_rwlock_write_lock_tm (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Try to execute critical section in a hardware memory transaction, if it fails or not available take a write lock</p>

<p>NOTE: An attempt to perform a HW I/O operation inside a hardware memory transaction always aborts the transaction since the CPU is not able to roll-back should the transaction fail. Therefore, hardware transactional locks are not advised to be used around <b>rte_eth_rx_burst()</b> and <b>rte_eth_tx_burst()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p> <h3>void rte_rwlock_write_unlock_tm (rte_rwlock_t * rwl) [inline], [static]</h3>
<p>Commit hardware memory transaction or release the write lock if the lock is used as a fall-back</p>

<p><b>Parameters</b></p>
<p><i>rwl</i> A pointer to a rwlock structure.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
