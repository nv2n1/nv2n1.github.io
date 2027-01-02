---
title: "genwqe_peek(1)"
name: "genwqe_peek"
section: "1"
letter: "g"
url: "/docs/linux/man/1-genwqe_peek/"
description: "genwqe_peek – IBM Hardware Accelerator Tool."
---

<p>genwqe_peek – IBM Hardware Accelerator Tool.</p> <h2>SYNOPSIS</h2>
<pre><code>genwqe_peek [-h] [-v,--verbose]</code></pre><h2>DESCRIPTION</h2>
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
<dt><b>-c</b>, <b>--count</b> &lt;num&gt;</dt> 
<dd>number of peeks do be done, 1: default.</dd> 
<dt><b>-e</b>, <b>--must-be</b> &lt;value&gt;</dt> 
<dd>compare and exit if not equal.</dd>
</dl>
<p><b>-n</b>, <b>--must-not-be</b> &lt;value&gt; compare and exit if equal.</p>
<dl> 
<dt><b>-a</b>, <b>--and-mask</b> &lt;value&gt;</dt> 
<dd>mask read value before compare.</dd> 
<dt><b>-p</b>, <b>--psl-bar</b> &lt;bar&gt;</dt> 
<dd>access PSL bar (CAPI only)</dd>
<dd>&lt;addr&gt;</dd></dl> <h3>Example:</h3>
<dl> 
 
<dd>genwqe_peek 0x0000 [00000000] 000000021032a178</dd> 
 
<dd>for CAPI card (<b>-A</b> CAPI)</dd> 
 
<dd>Reg 0x0000 CAPI Card Version Reg 1 (RO) Reg 0x0008 CAPI Card Version Reg 2 (RO) Reg 0x0080 CAPI Card Free Run Timer in 4 nsec (RO) Reg 0x0180 Queue Work Time in 4 nsec (RO) Reg 0x1000 ... 0x1028 6 Fir Registers (RW)</dd> 
 
<dd>Only CAPI (debugging):</dd> 
 
<dd>genwqe_peek <b>-ACAPI</b> <b>-C0</b> <b>--psl-bar</b>=<i>2</i> <b>--width</b>=<i>64</i> 0x150</dd>
</dl>
