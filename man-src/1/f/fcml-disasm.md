---
title: "fcml-disasm(1)"
name: "fcml-disasm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcml-disasm/"
description: "fcml-disasm – single-line disassembler"
---

<p>fcml-disasm – single-line disassembler</p> <h2>SYNOPSIS</h2>
<pre><code>fcml-disasm [-s] [-e] [-rc] [-rh] [-rz] [-rs] [-gas] [-asa&lt;size&gt;] [-osa&lt;size&gt;] -m&lt;size&gt; -ip &lt;address&gt; &lt;code&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>fcml-disasm</b> is a single-line disassembler for Intel <i>i</i>AP<i>x</i>86, IA-32 and EM64T CPUs, and compatible CPUs from other manufacturers.</p>
<p>It displays all possible interpretations of the given machine code.</p> <h2>OPTIONS</h2>
<p><b>fcml-disasm</b> accepts the following options:</p>
<dl> 
<dt><b>-s</b></dt> 
<dd>Prefer short instruction forms.</dd> 
<dt><b>-e</b></dt> 
<dd>Extend displacement sizes to address size attribute.</dd> 
<dt><b>-rc</b></dt> 
<dd>Render instruction code.</dd> 
<dt><b>-rh</b></dt> 
<dd>Render immediate values and displacements as hexadecimal.</dd> 
<dt><b>-rz</b></dt> 
<dd>Remove leading zeroes.</dd> 
<dt><b>-rs</b></dt> 
<dd>Render segment prefixes even when they are optional.</dd> 
<dt><b>-gas</b></dt> 
<dd>Use GNU Assembler dialect (also known as AT&amp;T). The Intel dialect is used by default.</dd> 
<dt><b>-asa</b>&lt;<i>size</i>&gt;</dt> 
<dd>Specify the size of the address size attribute (16, 32 or 64 for respectively 16, 32 and 63 bits).</dd> 
<dt><b>-osa</b>&lt;<i>size</i>&gt;</dt> 
<dd>Specify the size of the operand size attribute (16, 32 or 64 for respectively 16, 32 and 63 bits).</dd> 
<dt><b>-m</b>&lt;<i>size</i>&gt;</dt> 
<dd>Specify the addressing mode (16, 32 or 64).</dd> 
<dt><b>-ip</b> &lt;<i>address</i>&gt;</dt> 
<dd>Specify the instruction pointer address (IP, EIP or RIP).</dd>
</dl> <h2>AUTHORS</h2>
<p><b>fcml-disasm</b> was written by Slawomir Wojtasiak.</p>
<p>This manual page was written by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
