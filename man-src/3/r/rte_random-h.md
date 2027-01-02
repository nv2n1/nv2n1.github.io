---
title: "rte_random.h(3)"
name: "rte_random-h"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_random-h/"
description: "rte_random.h"
---

<p>rte_random.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Functions</h3><pre><code>void rte_srand (uint64_t seedval)
uint64_t rte_rand (void)
uint64_t rte_rand_max (uint64_t upper_bound)
double rte_drand (void)</code></pre><h2>Detailed Description</h2>
<p>Pseudo-random Generators in RTE</p>
<p>Definition in file <b>rte_random.h</b>.</p> <h2>Function Documentation</h2> <h3>void rte_srand (uint64_t seedval)</h3>
<p>Seed the pseudo-random generator.</p>

<p>The generator is automatically seeded by the EAL init with a timer value. It may need to be re-seeded by the user with a real random value.</p>

<p>This function is not multi-thread safe in regards to other <b>rte_srand()</b> calls, nor is it in relation to concurrent <b>rte_rand()</b>, <b>rte_rand_max()</b> or <b>rte_drand()</b> calls.</p>

<p><b>Parameters</b></p>
<p><i>seedval</i> The value of the seed.</p> <h3>uint64_t rte_rand (void )</h3>
<p>Get a pseudo-random value.</p>

<p>The generator is not cryptographically secure.</p>

<p><b>rte_rand()</b>, <b>rte_rand_max()</b> and <b>rte_drand()</b> are multi-thread safe, with the exception that they may not be called by multiple <i>unregistered</i> non-EAL threads in parallel.</p>

<p><b>Returns</b></p>
<p>A pseudo-random value between 0 and (1&lt;&lt;64)-1.</p> <h3>uint64_t rte_rand_max (uint64_t upper_bound)</h3>
<p>Generates a pseudo-random number with an upper bound.</p>

<p>This function returns an uniformly distributed (unbiased) random number less than a user-specified maximum value.</p>

<p><b>rte_rand()</b>, <b>rte_rand_max()</b> and <b>rte_drand()</b> are multi-thread safe, with the exception that they may not be called by multiple <i>unregistered</i> non-EAL threads in parallel.</p>

<p><b>Parameters</b></p>
<p><i>upper_bound</i> The upper bound of the generated number.</p>
<p><b>Returns</b></p>
<p>A pseudo-random value between 0 and (upper_bound-1).</p> <h3>double rte_drand (void )</h3>
<p>Generates a pseudo-random floating point number.</p>

<p>This function returns a non-negative double-precision floating random number uniformly distributed over the interval [0.0, 1.0).</p>

<p>The generator is not cryptographically secure.</p>

<p><b>rte_rand()</b>, <b>rte_rand_max()</b> and <b>rte_drand()</b> are multi-thread safe, with the exception that they may not be called by multiple <i>unregistered</i> non-EAL threads in parallel.</p>

<p><b>Returns</b></p>
<p>A pseudo-random value between 0 and 1.0.</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
