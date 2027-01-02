---
title: "Imager::Expr::Assem(3)"
name: "imager-expr-assem"
section: "3"
letter: "i"
url: "/docs/linux/man/3-imager-expr-assem/"
description: "Imager::Expr::Assem – This module is a simple Imager::Expr compiler that compiles a low-level language that has a nearly 1-to-1 relationship to the internal representation used for compiled register..."
---

<pre>  Imager::Expr::Assem - an assembler for producing code for the Imager
  register machine
</pre> <h2>SYNOPSIS</h2>
<pre><code>  use Imager::Expr::Assem;
  my $expr = Imager::Expr-&gt;new(assem=&gt;'...', ...)</code></pre><h2>DESCRIPTION</h2>
<p>This module is a simple Imager::Expr compiler that compiles a low-level language that has a nearly 1-to-1 relationship to the internal representation used for compiled register machine code.</p> <h3>Syntax</h3>
<p>Each line can contain multiple statements separated by semi-colons.</p>
<p>Anything after '#' in a line is ignored.</p>
<p>Types of statements:</p>
<dl> 
<dt>variable definition</dt> 

</dl> <p>&quot;var&quot; <i>name</i>:<i>type</i></p> <p>defines variable <i>name</i> to have <i>type</i>, which can be any of &quot;n&quot; or &quot;num&quot; for a numeric type or &quot;pixel&quot;, &quot;p&quot; or &quot;c&quot; for a pixel or color type.</p>
<p>Variable names cannot include white-space.</p> <dl> 
<dt>operators</dt> 
<dd>Operators can be split into 3 basic types, those that have a result value, those that don't and the null operator, eg. jump has no value. <p>The format for operators that return a value is typically:</p> </dd>
</dl> 
<p><i>result</i> = <i>operator</i> <i>operand</i> ...</p> <p>and for those that don't return a value:</p>

<p><i>operator</i> <i>operand</i></p> <p>where operator is any valid register machine operator, result is any variable defined with &quot;var&quot;, and operands are variables, constants or literals, or for jump operators, labels.</p>
<p>The set operator can be simplified to:</p>

<p><i>result</i> = <i>operator</i></p> <p>All operators maybe preceded by a label, which is any non-white-space text immediately followed by a colon (':').</p> <h2>BUGS</h2>
<p>Note that the current optimizer may produce incorrect optimization for your code, fortunately the optimizer will disable itself if you include any jump operator in your code. A single jump to anywhere after your final &quot;ret&quot; operator can be used to disable the optimizer without slowing down your code.</p>
<p>There's currently no high-level code generation that can generate code with loops or real conditions.</p> <h2>SEE ALSO</h2>
<p><b>Imager</b>(3), <i>transform.perl</i>, <i>regmach.c</i></p> <h2>AUTHOR</h2>
<p>Tony Cook &lt;tony@develop-help.com&gt;</p>
