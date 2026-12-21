---
title: "PR_RISCV_SET_ICACHE_FLUSH_CTX(2)"
name: "pr_riscv_set_icache_flush_ctx"
section: "2"
letter: "p"
url: "/docs/linux/man/2-pr_riscv_set_icache_flush_ctx/"
description: "PR_RISCV_SET_ICACHE_FLUSH_CTX – enable/disable icache flushing instructions in userspace"
---

<p>PR_RISCV_SET_ICACHE_FLUSH_CTX – enable/disable icache flushing instructions in userspace</p> <h2>LIBRARY</h2>
<p>Standard C library (<i>libc</i>, <i>-lc</i>)</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;linux/prctl.h&gt;  /* Definition of PR_* constants */
#include &lt;sys/prctl.h&gt;
int prctl(PR_RISCV_SET_ICACHE_FLUSH_CTX, unsigned long ctx,
          unsigned long scope);</code></pre><h2>DESCRIPTION</h2>
<p>The context and the scope can be provided using <i>ctx</i> and <i>scope</i> respectively.</p>
<p>When <i>scope</i> is set to <b>PR_RISCV_SCOPE_PER_PROCESS</b> all threads in the process are permitted to emit icache flushing instructions. Whenever any thread in the process is migrated, the corresponding hart's icache will be guaranteed to be consistent with instruction storage. This does not enforce any guarantees outside of migration. If a thread modifies an instruction that another thread may attempt to execute, the other thread must still emit an icache flushing instruction before attempting to execute the potentially modified instruction. This must be performed by the user-space program.</p>
<p>In per-thread context (i.e., <i>scope</i> is set to <b>PR_RISCV_SCOPE_PER_THREAD</b>) only the thread calling this function is permitted to emit icache flushing instructions. When the thread is migrated, the corresponding hart's icache will be guaranteed to be consistent with instruction storage.</p>
<p>On kernels configured without SMP, this prctl <b>PR_RISCV_SET_ICACHE_FLUSH_CTX</b> is a nop as migrations across harts will not occur.</p>
<p>The following values for <i>ctx</i> can be specified:</p>
<dl> 
<dt><b>PR_RISCV_CTX_SW_FENCEI_ON</b> (since Linux 6.10)</dt> 
<dd>Allow fence.i in user space.</dd> 
<dt><b>PR_RISCV_CTX_SW_FENCEI_OFF</b> (since Linux 6.10)</dt> 
<dd>Disallow fence.i in user space. All threads in a process will be affected when <i>scope</i> is set to <b>PR_RISCV_SCOPE_PER_PROCESS</b>. Therefore, caution must be taken; use this flag only when you can guarantee that no thread in the process will emit fence.i from this point onward.</dd>
</dl>
<p>The following values for <i>scope</i> can be specified:</p>
<dl> 
<dt><b>PR_RISCV_SCOPE_PER_PROCESS</b> (since Linux 6.10)</dt> 
<dd>Ensure the icache of any thread in this process is coherent with instruction storage upon migration.</dd> 
<dt><b>PR_RISCV_SCOPE_PER_THREAD</b> (since Linux 6.10)</dt> 
<dd>Ensure the icache of the current thread is coherent with instruction storage upon migration.</dd>
</dl> <h2>EXAMPLES</h2>
<p>The following files are meant to be compiled and linked with each other. The modify_instruction() function replaces an add with zero with an add with one, causing the instruction sequence in get_value() to change from returning a zero to returning a one.</p> <h3>Program source: cmodx.c</h3>
<pre>#include &lt;stdio.h&gt;
#include &lt;sys/prctl.h&gt;
extern int get_value(void);
extern void modify_instruction(void);
int
main(void)
{
    int value = get_value();
    printf(&quot;Value before cmodx: %d\n&quot;, value);
    // Call prctl before first fence.i is called
    prctl(PR_RISCV_SET_ICACHE_FLUSH_CTX, PR_RISCV_CTX_SW_FENCEI_ON,
          PR_RISCV_SCOPE_PER_PROCESS);
    modify_instruction();
    // Call prctl after final fence.i is called in process
    prctl(PR_RISCV_SET_ICACHE_FLUSH_CTX, PR_RISCV_CTX_SW_FENCEI_OFF,
          PR_RISCV_SCOPE_PER_PROCESS);
    value = get_value();
    printf(&quot;Value after cmodx: %d\n&quot;, value);
    return 0;
}
</pre> <h3>Program source: cmodx.S</h3>
<pre>.option norvc
.text
.global modify_instruction
modify_instruction:
lw a0, new_insn
lui a5,%hi(old_insn)
sw  a0,%lo(old_insn)(a5)
fence.i
ret
.section modifiable, &quot;awx&quot;
.global get_value
get_value:
li a0, 0
old_insn:
addi a0, a0, 0
ret
.data
new_insn:
addi a0, a0, 1
</pre> <h3>Expected result</h3>
<pre>Value before cmodx: 0
Value after cmodx: 1
</pre> <h2>STANDARDS</h2>
<p>Linux. RISC-V only.</p> <h2>HISTORY</h2>
<dl> 
<dt>Linux 6.10 (RISC-V).</dt> 
<dd></dd>
</dl> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/2-prctl/">prctl</a></b>(2)</p>
