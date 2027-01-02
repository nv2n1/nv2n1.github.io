---
title: "rte_timecounter(3)"
name: "rte_timecounter"
section: "3"
letter: "r"
url: "/docs/linux/man/3-rte_timecounter/"
description: "rte_timecounter"
---

<p>rte_timecounter</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;rte_time.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t cycle_last uint64_t nsec uint64_t nsec_mask uint64_t nsec_frac uint64_t cc_mask uint32_t cc_shift</p><h2>Detailed Description</h2>
<p>Structure to hold the parameters of a running cycle counter to assist in converting cycles to nanoseconds.</p>
<p>Definition at line <b>21</b> of file <b>rte_time.h</b>.</p> <h2>Field Documentation</h2> <h3>uint64_t cycle_last</h3>
<p>Last cycle counter value read.</p>
<p>Definition at line <b>23</b> of file <b>rte_time.h</b>.</p> <h3>uint64_t nsec</h3>
<p>Nanoseconds count.</p>
<p>Definition at line <b>25</b> of file <b>rte_time.h</b>.</p> <h3>uint64_t nsec_mask</h3>
<p>Bitmask separating nanosecond and sub-nanoseconds.</p>
<p>Definition at line <b>27</b> of file <b>rte_time.h</b>.</p> <h3>uint64_t nsec_frac</h3>
<p>Sub-nanoseconds count.</p>
<p>Definition at line <b>29</b> of file <b>rte_time.h</b>.</p> <h3>uint64_t cc_mask</h3>
<p>Bitmask for two's complement subtraction of non-64 bit counters.</p>
<p>Definition at line <b>31</b> of file <b>rte_time.h</b>.</p> <h3>uint32_t cc_shift</h3>
<p>Cycle to nanosecond divisor (power of two).</p>
<p>Definition at line <b>33</b> of file <b>rte_time.h</b>.</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for DPDK from the source code.</p>
