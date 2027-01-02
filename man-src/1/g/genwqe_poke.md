---
title: "genwqe_poke(1)"
name: "genwqe_poke"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_poke/"
description: "genwqe_poke – IBM Hardware Accelerator Tool."
---

<p>genwqe_poke – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_poke [-h] [-v,--verbose]</code></pre><h2>DESCRIPTION</h2>
<p><b>-C</b>,--card &lt;cardno&gt; can be (0...3)</p>
<p><b>-A</b>, <b>--accelerator-type</b>=<i>GENWQE</i>|CAPI CAPI is only available for System p</p>
<dl> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>print version.</dd> 
<dt><b>-q</b>, <b>--quiet</b></dt> 
<dd>quiece output.</dd> 
<dt><b>-w</b>, <b>--width</b> &lt;32|64&gt;</dt> 
<dd>access width, 64: default</dd> 
<dt><b>-X</b>, <b>--cpu</b> &lt;id&gt;</dt> 
<dd>only run on this CPU.</dd> 
<dt><b>-i</b>, <b>--interval</b> &lt;intv&gt;</dt> 
<dd>interval in usec, 0: default.</dd> 
<dt><b>-c</b>, <b>--count</b> &lt;mum&gt;</dt> 
<dd>number of pokes, 1: default</dd> 
<dt><b>-r</b>, <b>--read-back</b></dt> 
<dd>read back and verify.</dd> 
<dt><b>-p</b>, <b>--psl-bar</b> &lt;bar&gt;</dt> 
<dd>access PSL bar (CAPI only)</dd> 
<dt><b>-m</b>, <b>--mask</b> &lt;mask&gt;</dt> 
<dd>x = (x &amp; ~mask) | (val &amp; mask)</dd>
<dd>&lt;addr&gt; &lt;val&gt;</dd></dl> <h3>Example:</h3>
<dl> 
 
<dd>genwqe_poke 0x0000000 0xdeadbeef</dd>
</dl> <h3>Testcase to trigger error recovery code on genwqe card:</h3>
<dl> 
 
<dd>Fatal GFIR:</dd> 
 
<dd>genwqe_poke <b>-C0</b> 0x00000008 0x001</dd> 
 
<dd>Info GFIR by writing to VF:</dd> 
 
<dd>genwqe_poke <b>-C2</b> 0x00020020 0x800</dd> 
 
<dd>Registers for Capi card (<b>-A</b> CAPI)</dd>
</dl>
<dl> 
<dt>FIR Reg:</dt> 
<dd>0x1000 ... 0x1028, 6 Regs</dd>
<dd>Err. Inj Reg: 0x1800 and 0x1808 Agr. Regs: 0x2000 and 0x2078 Gzip Regs: 0x2100 and 0x2178</dd> 
 
<dd>Only CAPI (debugging):</dd> 
 
<dd>genwqe_poke <b>-ACAPI</b> <b>-C0</b> <b>--psl-bar</b>=<i>2</i> <b>--width</b>=<i>64</i> <b>--mask</b> &lt;mask&gt; &lt;offs&gt; &lt;data&gt;</dd></dl>
