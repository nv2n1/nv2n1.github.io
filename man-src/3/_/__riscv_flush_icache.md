---
title: "__riscv_flush_icache(3)"
name: "__riscv_flush_icache"
section: "3"
letter: "_"
url: "/docs/linux/man/3-__riscv_flush_icache/"
description: "__riscv_flush_icache – Flush icaches on RISC-V"
---

<p>__riscv_flush_icache – Flush icaches on RISC-V</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;sys/cachectl.h&gt;
int __riscv_flush_icache(void *start, void *end, unsigned long flags);</code></pre><h2>DESCRIPTION</h2>
<p><b>__riscv_flush_icache</b>() enforces ordering between stores and instruction cache fetches.</p>
<p>The range of addresses over which ordering is enforced is specified by <i>start</i> and <i>end</i>.</p>
<p>The <i>flags</i> argument controls the extent of this ordering, with the default behavior (a <i>flags</i> value of 0) being to enforce the fence on all threads in the current process. Setting the <b>SYS_RISCV_FLUSH_ICACHE_LOCAL</b> bit allows users to indicate that enforcing ordering on only the current thread is necessary. All other bits in <i>flags</i> are reserved.</p> <h2>STANDARDS</h2>
<p>Linux on RISC-V.</p> <h2>HISTORY</h2>
<p>Linux 4.15. glibc 2.27.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-syscall/">syscall</a></b>(2)</p>
