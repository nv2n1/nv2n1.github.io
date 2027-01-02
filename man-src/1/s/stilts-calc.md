---
title: "stilts-calc(1)"
name: "stilts-calc"
section: "1"
letter: "s"
url: "/docs/linux/man/1-stilts-calc/"
description: "stilts-calc – Evaluates expressions"
---

<p>stilts-calc – Evaluates expressions</p> <h2>SYNOPSIS</h2>
<pre><code>stilts calc [expression=&lt;expr&gt;] [table=&lt;table&gt;]</code></pre><h2>DESCRIPTION</h2>
<p><i>calc</i> is a very simple utility for evaluating expressions. It uses the same expression evaluator as is used in <i>tpipe</i> and the other generic table tasks for things like creating new columns, so it can be used as a quick test to see what expressions work, or in order to evaluate expressions using the various algebraic functions documented in SUN/256. Since usually no table is involved, you can't refer to column names in the expressions. It has one mandatory parameter, the expression to evaluate, and writes the result to the screen.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>expression=</b><i>&lt;expr&gt;</i></dt> 

</dl>
<p>An expression to evaluate. The functions in SUN/256 can be used.</p> <dl> 
<dt><b>table=</b><i>&lt;table&gt;</i></dt> 

</dl>
<p>A table which provides the context within which <i>expression</i> is evaluated. This parameter is optional, and will usually not be required; its only purpose is to allow use of constant expressions (table parameters) associated with the table. These can be referenced using identifiers of the form <i>param$*</i>, <i>ucd$*</i> or <i>utype$*</i> - see SUN/256 for more detail.</p> <h2>SEE ALSO</h2>
<p><b>stilts</b>(1)</p>
<p>If the package stilts-doc is installed, the full documentation <b>SUN/256</b> is available in HTML format: <br/> file:///usr/share/doc/stilts/sun256/index.html</p> <h2>VERSION</h2>
<p>STILTS version 3.5.4-debian</p>
<p>This is the Debian version of Stilts, which lack the support of some file formats and network protocols. For differences see <br/> file:///usr/share/doc/stilts/README.Debian</p> <h2>AUTHOR</h2>
<p>Mark Taylor (Bristol University)</p>
