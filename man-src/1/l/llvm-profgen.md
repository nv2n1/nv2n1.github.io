---
title: "llvm-profgen(1)"
name: "llvm-profgen"
section: "1"
letter: "l"
url: "/docs/linux/man/1-llvm-profgen/"
description: "llvm-profgen – LLVM SPGO profile generation tool"
---

<p>llvm-profgen – LLVM SPGO profile generation tool</p> <h2>SYNOPSIS</h2>
<pre><code>llvm-profgen [commands] [options]</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llvm-profgen</b> utility generates a profile data file from given perf script data files for sample-based profile guided optimization(SPGO).</p> <h2>COMMANDS</h2>
<p>At least one of the following commands are required:</p> <dl> 
<dt><b>--perfscript=&lt;string[,string,...]&gt;</b></dt> 
<dd>Path of perf-script trace created by Linux perf tool with <i>script</i> command(the raw perf.data should be profiled with -b).</dd>
</dl><dl> 
<dt><b>--binary=&lt;string[,string,...]&gt;</b></dt> 
<dd>Path of the input profiled binary files.</dd>
</dl><dl> 
<dt><b>--output=&lt;string&gt;</b></dt> 
<dd>Path of the output profile file.</dd>
</dl><h2>OPTIONS</h2>
<p><b>llvm-profgen</b> supports the following options:</p> <dl> 
<dt><b>--format=[text|binary|extbinary|compbinary|gcc]</b></dt> 
<dd>Specify the format of the generated profile. Supported &lt;format&gt; are <i>text</i>, <i>binary</i>, <i>extbinary</i>, <i>compbinary</i>, <i>gcc</i>, see <i>llvm-profdata</i> for more descriptions of the format.</dd>
</dl><dl> 
<dt><b>--show-mmap-events</b></dt> 
<dd>Print mmap events.</dd>
</dl><dl> 
<dt><b>--show-disassembly</b></dt> 
<dd>Print disassembled code.</dd>
</dl><dl> 
<dt><b>--x86-asm-syntax=[att|intel]</b></dt> 
<dd>Specify whether to print assembly code in AT&amp;T syntax (the default) or Intel syntax.</dd>
</dl><h2>Author</h2>
<p>Maintained by the LLVM Team (https://llvm.org/).</p> <h2>Copyright</h2>
<p>2003-2026, LLVM Project</p>
