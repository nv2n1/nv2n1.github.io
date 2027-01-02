---
title: "runantlr(1)"
name: "runantlr"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runantlr/"
description: "ANTLR – ANother Tool for Language Recognition"
---

<p>ANTLR – ANother Tool for Language Recognition</p> <h2>SYNOPSIS</h2>
<pre><code>java antlr.Tool or runantlr ["args"] file.g</code></pre><h2>DESCRIPTION</h2>
<p>ANTLR, ANother Tool for Language Recognition, (formerly PCCTS) is a language tool that provides a framework for constructing recognizers, compilers, and translators from grammatical descriptions containing C++ or Java actions.</p>
<dl> 
<dt><b>-o</b> <i>outputDir</i></dt> 
<dd>specify output directory where all output generated.</dd> 
<dt><b>-glib</b> <i>superGrammar</i></dt> 
<dd>specify location of supergrammar file.</dd> 
<dt><b>-debug</b></dt> 
<dd>launch the ParseView debugger upon parser invocation.</dd> 
<dt><b>-html</b></dt> 
<dd>generate an html file from your grammar (minus actions).</dd> 
<dt><b>-diagnostic</b></dt> 
<dd>generate a textfile with diagnostics.</dd> 
<dt><b>-trace</b></dt> 
<dd>have all rules call traceIn/traceOut.</dd> 
<dt><b>-traceParser</b></dt> 
<dd>have parser rules call traceIn/traceOut.</dd> 
<dt><b>-traceLexer</b></dt> 
<dd>have lexer rules call traceIn/traceOut.</dd> 
<dt><b>-traceTreeParser</b></dt> 
<dd>have tree parser rules call traceIn/traceOut.  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by John Leuner &lt;jewel@debian.org&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-java/">java</a></b>(1), <b>http://www.antlr.org/</b></p>
