---
title: "fcml-asm(1)"
name: "fcml-asm"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fcml-asm/"
description: "fcml-asm – single-line assembler"
---

<p>fcml-asm – single-line assembler</p> <h2>SYNOPSIS</h2>
<pre><code>fcml-asm [-abs] [-sib] [-rex] [-all] [-gas] [-asa&lt;size&gt;] [-osa&lt;size&gt;] -m&lt;size&gt; -ip &lt;address&gt; &lt;instruction&gt;</code></pre><h2>DESCRIPTION</h2>
<p><b>fcml-asm</b> is a single-line assembler for Intel <i>i</i>AP<i>x</i>86, IA-32 and EM64T CPUs, and compatible CPUs from other manufacturers.</p>
<p>It displays all possible encodings of the given assembly-language instruction.</p> <h2>OPTIONS</h2>
<p><b>fcml-asm</b> accepts the following options:</p>
<dl> 
<dt><b>-abs</b></dt> 
<dd>Prefer absolute memory addressing where possible. This is particularly useful in 64-bit mode, for RIP addressing.</dd> 
<dt><b>-sib</b></dt> 
<dd>Prefer encoding using a SIB byte (scale * index + base).</dd> 
<dt><b>-rex</b></dt> 
<dd>Use a REX prefix even if it is optional.</dd> 
<dt><b>-all</b></dt> 
<dd>Return all possible forms of the instruction.</dd> 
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
<p><b>fcml-asm</b> was written by Slawomir Wojtasiak.</p>
<p>This manual page was written by Stephen Kitt &lt;skitt@debian.org&gt;, for the Debian GNU/Linux system (but may be used by others).</p>
