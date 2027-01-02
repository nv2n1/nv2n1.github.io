---
title: "Imager::regmach(3)"
name: "imager-regmach"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-regmach/"
description: "Imager::regmach – documents the register virtual machine used by Imager::transform2()."
---

<p>Imager::regmach – documents the register virtual machine used by Imager::transform2().</p> <h2>SYNOPSIS</h2>
<pre><code>The register machine is a complete rewrite of the stack machine originally used by Imager::transform(), written for use by Imager::transform2().</code></pre><h2>DESCRIPTION</h2>
<p>(This document might be a little incoherent.)</p>
<p>The register machine is a fast implementation of a small instruction set designed for evaluating an arithmetic expression to produce a color for an image.</p>
<p>The machine takes as input:</p>
<dl> 
<dt>instructions</dt> 
<dd>An array of instructions</dd> 
<dt>numeric registers</dt> 
<dd>An array of numeric registers. Some registers are initialized as literals.</dd> 
<dt>color registers</dt> 
<dd>An array of color registers. Currently these registers aren't initialized.</dd> 
<dt>input images</dt> 
<dd>An array of Imager i_img pointers. The &quot;getpn&quot; operators read pixels from these images.</dd>
</dl>
<p>The instructions supplied each take up to 4 input numeric or color registers with a single output numeric or color register. The machine attempts to execute instructions as safely as possible, assuming that correct instructions have been provided, eg. the machine protects against divide by zero, but doesn't check register numbers for validity.</p>
<p>The final instruction must be a &quot;ret&quot; instruction, which returns the result ;)</p> <h3>Adding new instructions</h3>
<p>To add a new instruction:</p>
<dl> 
<dt>1.</dt> 
<dd>Add a new opcode to the enumeration in <i>regmach.h</i> - make sure to add comment after the enum name giving the input registers (&quot;rX&quot; for numeric, &quot;pX&quot; for color) that the instruction takes. These must be in the order that the instruction expects to take the. Put a letter (r or p) after -&gt; to indicate the result type.</dd> 
<dt>2.</dt> 
<dd>Add a case to <i>regmach.c</i> that executes the instruction.</dd> 
<dt>3.</dt> 
<dd>make</dd>
</dl>
<p>The <i>Makefile</i> should rebuild the <i>Regops.pm</i> file, and your new instruction will be added as a function.</p>
<p>If you want to add a single alternative instruction that might take different argument types (it must take the same number of parameters), create another instruction with that name followed by a p. The current expression parsers explicitly look for such instruction names.</p> <h3>Future directions</h3>
<p>Conditional and non-conditional jumps to implement iteration. This will break the current optimizer in Imager::Expr (and the compilers for both expression compilers, for that matter.)</p>
<p>Complex arithmetic (Addi suggested this one). This would most likely be a separate machine. Otherwise we'll have a very significant performance loss.</p> <h2>WARNINGS</h2>
<p>If you feed bad 'machine code' to the register machine, you have a good chance of a &quot;SIGSEGV&quot;.</p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tonyc@cpan.org&gt;, Arnar M. Hrafnkelsson</p>
