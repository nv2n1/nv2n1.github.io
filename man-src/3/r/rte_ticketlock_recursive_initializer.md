---
title: "RTE_TICKETLOCK_RECURSIVE_INITIALIZER(3)"
name: "rte_ticketlock_recursive_initializer"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_ticketlock_recursive_initializer/"
description: "rte_ticketlock.h"
---

<p>rte_ticketlock.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_common.h&gt;
#include &lt;rte_lcore.h&gt;
#include &lt;rte_pause.h&gt;
#include &lt;rte_stdatomic.h&gt;</code></pre><h3>Data Structures</h3><p>union rte_ticketlock_t</p><h3>Macros</h3><pre><code>#define RTE_TICKETLOCK_INITIALIZER { 0 }
#define TICKET_LOCK_INVALID_ID -1
#define RTE_TICKETLOCK_RECURSIVE_INITIALIZER</code></pre><h3>Functions</h3><pre><code>static void rte_ticketlock_init (rte_ticketlock_t *tl)
static void rte_ticketlock_lock (rte_ticketlock_t *tl)
static void rte_ticketlock_unlock (rte_ticketlock_t *tl)
static int rte_ticketlock_trylock (rte_ticketlock_t *tl)
static int rte_ticketlock_is_locked (rte_ticketlock_t *tl)
static void rte_ticketlock_recursive_init (rte_ticketlock_recursive_t *tlr)
static void rte_ticketlock_recursive_lock (rte_ticketlock_recursive_t *tlr)
static void rte_ticketlock_recursive_unlock (rte_ticketlock_recursive_t *tlr)
static int rte_ticketlock_recursive_trylock (rte_ticketlock_recursive_t *tlr)</code></pre><h2>Detailed Description</h2>
<p>RTE ticket locks</p>

<p>This file defines an API for ticket locks, which give each waiting thread a ticket and take the lock one by one, first come, first serviced.</p>

<p>All locks must be initialised before use, and only initialised once.</p>
<p>Definition in file <b>rte_ticketlock.h</b>.</p> <h2>Macro Definition Documentation</h2> <h3>#define RTE_TICKETLOCK_INITIALIZER { 0 }</h3>
<p>A static ticketlock initializer.</p>
<p>Definition at line <b>43</b> of file <b>rte_ticketlock.h</b>.</p> <h3>#define TICKET_LOCK_INVALID_ID -1</h3>
<p>The rte_ticketlock_recursive_t type.</p>
<p>Definition at line <b>128</b> of file <b>rte_ticketlock.h</b>.</p> <h3>#define RTE_TICKETLOCK_RECURSIVE_INITIALIZER</h3>
<p><b>Value:</b></p>
<pre>                          {RTE_TICKETLOCK_INITIALIZER, \
                          TICKET_LOCK_INVALID_ID, 0}</pre>

<p>A static recursive ticketlock initializer.</p>
<p>Definition at line <b>139</b> of file <b>rte_ticketlock.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_ticketlock_init (<b>rte_ticketlock_t</b> * tl) [inline], [static]</h3>
<p>Initialize the ticketlock to an unlocked state.</p>

<p><b>Parameters</b></p>
<p><i>tl</i> A pointer to the ticketlock.</p>
<p>Definition at line <b>52</b> of file <b>rte_ticketlock.h</b>.</p> <h3>void rte_ticketlock_lock (<b>rte_ticketlock_t</b> * tl) [inline], [static]</h3>
<p>Take the ticketlock.</p>

<p><b>Parameters</b></p>
<p><i>tl</i> A pointer to the ticketlock.</p>
<p>Definition at line <b>64</b> of file <b>rte_ticketlock.h</b>.</p> <h3>void rte_ticketlock_unlock (<b>rte_ticketlock_t</b> * tl) [inline], [static]</h3>
<p>Release the ticketlock.</p>

<p><b>Parameters</b></p>
<p><i>tl</i> A pointer to the ticketlock.</p>
<p>Definition at line <b>78</b> of file <b>rte_ticketlock.h</b>.</p> <h3>int rte_ticketlock_trylock (<b>rte_ticketlock_t</b> * tl) [inline], [static]</h3>
<p>Try to take the lock.</p>

<p><b>Parameters</b></p>
<p><i>tl</i> A pointer to the ticketlock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is successfully taken; 0 otherwise.</p>
<p>Definition at line <b>93</b> of file <b>rte_ticketlock.h</b>.</p> <h3>int rte_ticketlock_is_locked (<b>rte_ticketlock_t</b> * tl) [inline], [static]</h3>
<p>Test if the lock is taken.</p>

<p><b>Parameters</b></p>
<p><i>tl</i> A pointer to the ticketlock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is currently taken; 0 otherwise.</p>
<p>Definition at line <b>118</b> of file <b>rte_ticketlock.h</b>.</p> <h3>void rte_ticketlock_recursive_init (rte_ticketlock_recursive_t * tlr) [inline], [static]</h3>
<p>Initialize the recursive ticketlock to an unlocked state.</p>

<p><b>Parameters</b></p>
<p><i>tlr</i> A pointer to the recursive ticketlock.</p>
<p>Definition at line <b>149</b> of file <b>rte_ticketlock.h</b>.</p> <h3>void rte_ticketlock_recursive_lock (rte_ticketlock_recursive_t * tlr) [inline], [static]</h3>
<p>Take the recursive ticketlock.</p>

<p><b>Parameters</b></p>
<p><i>tlr</i> A pointer to the recursive ticketlock.</p>
<p>Definition at line <b>163</b> of file <b>rte_ticketlock.h</b>.</p> <h3>void rte_ticketlock_recursive_unlock (rte_ticketlock_recursive_t * tlr) [inline], [static]</h3>
<p>Release the recursive ticketlock.</p>

<p><b>Parameters</b></p>
<p><i>tlr</i> A pointer to the recursive ticketlock.</p>
<p>Definition at line <b>181</b> of file <b>rte_ticketlock.h</b>.</p> <h3>int rte_ticketlock_recursive_trylock (rte_ticketlock_recursive_t * tlr) [inline], [static]</h3>
<p>Try to take the recursive lock.</p>

<p><b>Parameters</b></p>
<p><i>tlr</i> A pointer to the recursive ticketlock.</p>
<p><b>Returns</b></p>
<p>1 if the lock is successfully taken; 0 otherwise.</p>
<p>Definition at line <b>199</b> of file <b>rte_ticketlock.h</b>.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
