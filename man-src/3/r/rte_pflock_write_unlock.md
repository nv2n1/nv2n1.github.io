---
title: "rte_pflock_write_unlock(3)"
name: "rte_pflock_write_unlock"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_pflock_write_unlock/"
description: "rte_pflock.h"
---

<p>rte_pflock.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_pause.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>struct rte_pflock</p><h3>Macros</h3><pre><code>#define RTE_PFLOCK_INITIALIZER { }</code></pre><h3>Functions</h3><pre><code>static void rte_pflock_init (struct rte_pflock *pf)
static void rte_pflock_read_lock (rte_pflock_t *pf)
static void rte_pflock_read_unlock (rte_pflock_t *pf)
static void rte_pflock_write_lock (rte_pflock_t *pf)
static void rte_pflock_write_unlock (rte_pflock_t *pf)</code></pre><h2>Detailed Description</h2>
<p>Phase-fair locks</p>

<p>This file defines an API for phase-fair reader writer locks, which is a variant of typical reader-writer locks that prevent starvation. In this type of lock, readers and writers alternate. This significantly reduces the worst-case blocking for readers and writers.</p>

<p>This is an implementation derived from FreeBSD based on the work described in: Brandenburg, B. and Anderson, J. 2010. Spin-Based Reader-Writer Synchronization for Multiprocessor Real-Time Systems</p>

<p>All locks must be initialised before use, and only initialised once.</p>
<p>Definition in file <b>rte_pflock.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_PFLOCK_INITIALIZER { }</h3>
<p>A static pflock initializer.</p>
<p>Definition at line <b>79</b> of file <b>rte_pflock.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_pflock_init (struct <b>rte_pflock</b> * pf) [inline], [static]</h3>
<p>Initialize the pflock to an unlocked state.</p>

<p><b>Parameters</b></p>
<p><i>pf</i> A pointer to the pflock.</p>
<p>Definition at line <b>88</b> of file <b>rte_pflock.h</b>.</p> <h3>void rte_pflock_read_lock (rte_pflock_t * pf) [inline], [static]</h3>
<p>Take a pflock for read.</p>

<p><b>Parameters</b></p>
<p><i>pf</i> A pointer to a pflock structure.</p>
<p>Definition at line <b>103</b> of file <b>rte_pflock.h</b>.</p> <h3>void rte_pflock_read_unlock (rte_pflock_t * pf) [inline], [static]</h3>
<p>Release a pflock locked for reading.</p>

<p><b>Parameters</b></p>
<p><i>pf</i> A pointer to the pflock structure.</p>
<p>Definition at line <b>127</b> of file <b>rte_pflock.h</b>.</p> <h3>void rte_pflock_write_lock (rte_pflock_t * pf) [inline], [static]</h3>
<p>Take the pflock for write.</p>

<p><b>Parameters</b></p>
<p><i>pf</i> A pointer to the pflock structure.</p>
<p>Definition at line <b>139</b> of file <b>rte_pflock.h</b>.</p> <h3>void rte_pflock_write_unlock (rte_pflock_t * pf) [inline], [static]</h3>
<p>Release a pflock held for writing.</p>

<p><b>Parameters</b></p>
<p><i>pf</i> A pointer to a pflock structure.</p>
<p>Definition at line <b>173</b> of file <b>rte_pflock.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
