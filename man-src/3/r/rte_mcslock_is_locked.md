---
title: "rte_mcslock_is_locked(3)"
name: "rte_mcslock_is_locked"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_mcslock_is_locked/"
description: "rte_mcslock.h"
---

<p>rte_mcslock.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_lcore.h&gt;
#include &lt;rte_common.h&gt;
#include &lt;rte_pause.h&gt;
#include &lt;rte_branch_prediction.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_mcslock</p><h3>Typedefs</h3><pre><code>typedef struct rte_mcslock rte_mcslock_t</code></pre><h3>Functions</h3><pre><code>static void rte_mcslock_lock (1(rte_mcslock_t *) *msl, rte_mcslock_t *me)
static void rte_mcslock_unlock (1(rte_mcslock_t *) *msl, 1(rte_mcslock_t *) me)
static int rte_mcslock_trylock (1(rte_mcslock_t *) *msl, rte_mcslock_t *me)
static int rte_mcslock_is_locked (1(rte_mcslock_t *) msl)</code></pre><h2>Detailed Description</h2>
<p>RTE MCS lock</p>

<p>This file defines the main data structure and APIs for MCS queued lock.</p>

<p>The MCS lock (proposed by John M. Mellor-Crummey and Michael L. Scott) provides scalability by spinning on a CPU/thread local variable which avoids expensive cache bouncings. It provides fairness by maintaining a list of acquirers and passing the lock to each CPU/thread in the order they acquired the lock.</p>
<p>Definition in file <b>rte_mcslock.h</b>.</p> <h2>Typedef Documentation</h2> <h3><b>typedef</b> struct <b>rte_mcslock</b> <b>rte_mcslock_t</b></h3>
<p>The <b>rte_mcslock_t</b> type.</p> <h2>Function Documentation</h2> <h3>void rte_mcslock_lock (1(<b>rte_mcslock_t</b> *) * msl, <b>rte_mcslock_t</b> * me) [inline], [static]</h3>
<p>Take the MCS lock.</p>

<p><b>Parameters</b></p>
<p><i>msl</i> A pointer to the pointer of a MCS lock. When the lock is initialized or declared, the msl pointer should be set to NULL.
<br/>
<i>me</i> A pointer to a new node of MCS lock. Each CPU/thread acquiring the lock should use its 'own node'.</p>
<p>Definition at line <b>52</b> of file <b>rte_mcslock.h</b>.</p> <h3>void rte_mcslock_unlock (1(<b>rte_mcslock_t</b> *) * msl, 1(<b>rte_mcslock_t</b> *) me) [inline], [static]</h3>
<p>Release the MCS lock.</p>

<p><b>Parameters</b></p>
<p><i>msl</i> A pointer to the pointer of a MCS lock.
<br/>
<i>me</i> A pointer to the node of MCS lock passed in rte_mcslock_lock.</p>
<p>Definition at line <b>116</b> of file <b>rte_mcslock.h</b>.</p> <h3>int rte_mcslock_trylock (1(<b>rte_mcslock_t</b> *) * msl, <b>rte_mcslock_t</b> * me) [inline], [static]</h3>
<p>Try to take the lock.</p>

<p><b>Parameters</b></p>
<p><i>msl</i> A pointer to the pointer of a MCS lock.
<br/>
<i>me</i> A pointer to a new node of MCS lock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is successfully taken; 0 otherwise.</p>
<p>Definition at line <b>172</b> of file <b>rte_mcslock.h</b>.</p> <h3>int rte_mcslock_is_locked (1(<b>rte_mcslock_t</b> *) msl) [inline], [static]</h3>
<p>Test if the lock is taken.</p>

<p><b>Parameters</b></p>
<p><i>msl</i> A pointer to a MCS lock node.</p>
<p><b>Returns</b></p>
<p>1 if the lock is currently taken; 0 otherwise.</p>
<p>Definition at line <b>199</b> of file <b>rte_mcslock.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
