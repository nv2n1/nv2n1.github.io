---
title: "cpu_mark_t(3)"
name: "cpu_mark_t"
section: "3"
letter: "c"
url: "/docs/linux/man/3-cpu_mark_t/"
description: "cpu_mark_t – Internal structure, used in cpu_tsc_mark, cpu_tsc_unmark and cpu_clock_by_mark."
---

<p>cpu_mark_t – Internal structure, used in cpu_tsc_mark, cpu_tsc_unmark and cpu_clock_by_mark.</p>
 <h2>SYNOPSIS</h2>
<pre><code>#include &lt;libcpuid.h&gt;</code></pre><h3>Data Fields</h3><p>uint64_t tsc uint64_t sys_clock</p><h2>Detailed Description</h2>
<p>Internal structure, used in cpu_tsc_mark, cpu_tsc_unmark and cpu_clock_by_mark.</p> <h2>Field Documentation</h2> <h3>uint64_t cpu_mark_t::sys_clock</h3>
<p>In microsecond resolution</p> <h3>uint64_t cpu_mark_t::tsc</h3>
<p>Time-stamp from RDTSC</p>
 <h2>Author</h2>
<p>Generated automatically by Doxygen for libcpuid from the source code.</p>
