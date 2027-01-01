---
title: "npx(4)"
name: "npx"
section: "4"
letter: "n"
url: "/docs/linux/man/4-npx/"
description: "npx – Numeric Processing Extension coprocessor"
---

<p><code>npx</code> – Numeric Processing Extension coprocessor</p> <h2>SYNOPSIS</h2>
<pre><code>device npx
hint.npx.0.at="nexus"
hint.npx.0.port="0x0F0"
hint.npx.0.flags="0x0"
hint.npx.0.irq="13"</code></pre><h2>DESCRIPTION</h2>
<p>The <code>npx</code> driver enables the use of the system's Numeric Processing Extension coprocessor. Numeric processing extensions are present in systems with 486DX CPUs and in systems with 387 or 487SX coprocessors. The <code>npx</code> driver is required for proper system functioning. If there is no NPX in the system, the system will not boot.</p>
<p>The flags for npx0 are:</p>

<dl> 
<dt>0x01</dt> 
<dd>do not use the NPX registers to optimize bcopy.</dd> 
<dt>0x02</dt> 
<dd>do not use the NPX registers to optimize bzero.</dd> 
<dt>0x04</dt> 
<dd>do not use the NPX registers to optimize copyin or copyout.</dd>
</dl>
<p>The NPX registers are normally used to optimize copying and zeroing when all of the following conditions are satisfied:</p>

<ol> <li><code>cpu I586_CPU</code> is an option</li> <li>the CPU is an i586 (perhaps not a Pentium)</li> <li>the probe for npx0 succeeds</li> <li>INT 16 exception handling works.</li>
</ol>
<p>Then copying and zeroing using the NPX registers is normally 30-100% faster.</p>
<p>The flags can be used to control cases where it does not work or is slower. Setting them at boot time using hints works correctly (the optimizations are not used until later in the bootstrap when npx0 is attached).</p> <h2>BUGS</h2>
<p>There are lots of them, especially on old cheap motherboards. In particular, some motherboards do not have the interrupt lines from the NPX to the CPU wired properly.</p>
