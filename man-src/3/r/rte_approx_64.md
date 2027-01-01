---
title: "rte_approx_64(3)"
name: "rte_approx_64"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_approx_64/"
description: "rte_approx.h"
---

<p>rte_approx.h</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;stdint.h&gt;</code></pre><h3>Functions</h3><pre><code>int rte_approx (double alpha, double d, uint32_t *p, uint32_t *q)
int rte_approx_64 (double alpha, double d, uint64_t *p, uint64_t *q)</code></pre><h2>Detailed Description</h2>
<p>RTE Rational Approximation</p>

<p>Given a rational number alpha with 0 &lt; alpha &lt; 1 and a precision d, the goal is to find positive integers p, q such that alpha - d &lt; p/q &lt; alpha + d, and q is minimal.</p>
<p>Definition in file <b>rte_approx.h</b>.</p> <h2>Function Documentation</h2> <h3>int rte_approx (double alpha, double d, uint32_t * p, uint32_t * q)</h3>
<p>Find best rational approximation</p>

<p><b>Parameters</b></p>
<p><i>alpha</i> Rational number to approximate
<br/>
<i>d</i> Precision for the rational approximation
<br/>
<i>p</i> Pointer to pre-allocated space where the numerator of the rational approximation will be stored when operation is successful
<br/>
<i>q</i> Pointer to pre-allocated space where the denominator of the rational approximation will be stored when operation is successful</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h3>int rte_approx_64 (double alpha, double d, uint64_t * p, uint64_t * q)</h3>
<p>Find best rational approximation (64 bit version)</p>

<p><b>Parameters</b></p>
<p><i>alpha</i> Rational number to approximate
<br/>
<i>d</i> Precision for the rational approximation
<br/>
<i>p</i> Pointer to pre-allocated space where the numerator of the rational approximation will be stored when operation is successful
<br/>
<i>q</i> Pointer to pre-allocated space where the denominator of the rational approximation will be stored when operation is successful</p>
<p><b>Returns</b></p>
<p>0 upon success, error code otherwise</p> <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
