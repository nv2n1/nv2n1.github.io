---
title: "antlr3(1)"
name: "antlr3"
section: "1"
letter: "a"
url: "/docs/linux/man/1-antlr3/"
description: "ANTLR – ANother Tool for Language Recognition, version 3"
---

<p>ANTLR – ANother Tool for Language Recognition, version 3</p> <h2>SYNOPSIS</h2>
<pre><code>antlr3 [args] file.g [ file2.g file3.g ...]</code></pre><h2>DESCRIPTION</h2>
<p>ANTLR (ANother Tool for Language Recognition) is a parser generator for reading, processing, executing, or translating structured text or binary files. It's widely used to build languages, tools, and frameworks. From a grammar, ANTLR generates a parser that can build and walk parse trees.</p>
<dl> 
<dt><b>-o</b> <i>outputDir</i></dt> 
<dd>specify output directory where all output generated.</dd> 
<dt><b>-fo</b> <i>outputDir</i></dt> 
<dd>same as -o but force even files with relative paths to dir.</dd> 
<dt><b>-lib</b> <i>dir</i></dt> 
<dd>specify location of token files.</dd> 
<dt><b>-depend</b></dt> 
<dd>generate file dependencies.</dd> 
<dt><b>-report</b></dt> 
<dd>print out a report about the grammar(s) processed.</dd> 
<dt><b>-print</b></dt> 
<dd>print out the grammar without actions.</dd> 
<dt><b>-debug</b></dt> 
<dd>generate a parser that emits debugging events.</dd> 
<dt><b>-profile</b></dt> 
<dd>generate a parser that computes profiling information.</dd> 
<dt><b>-trace</b></dt> 
<dd>generate a recognizer that traces rule entry/exit.</dd> 
<dt><b>-nfa</b></dt> 
<dd>generate an NFA for each rule.</dd> 
<dt><b>-dfa</b></dt> 
<dd>generate a DFA for each decision point.</dd> 
<dt><b>-message-format</b> <i>name</i></dt> 
<dd>specify output style for messages.</dd> 
<dt><b>-verbose</b></dt> 
<dd>generate ANTLR version and other information.</dd> 
<dt><b>-make</b></dt> 
<dd>only build if generated files older than grammar.</dd> 
<dt><b>-version</b></dt> 
<dd>print the version of ANTLR and exit.</dd> 
<dt><b>-language</b> <i>L</i></dt> 
<dd>override language grammar option; generate L</dd> 
<dt><b>-X</b></dt> 
<dd>display the list of extended arguments</dd> 
<dt><b>-Xgrtree</b></dt> 
<dd>print the grammar AST</dd> 
<dt><b>-Xdfa</b></dt> 
<dd>print DFA as text</dd> 
<dt><b>-Xnoprune</b></dt> 
<dd>test lookahead against EBNF block exit branches</dd> 
<dt><b>-Xnocollapse</b></dt> 
<dd>collapse incident edges into DFA states</dd> 
<dt><b>-Xdbgconversion</b></dt> 
<dd>dump lots of info during NFA conversion</dd> 
<dt><b>-Xconversiontimeout</b></dt> 
<dd>use to restrict NFA conversion exponentiality</dd> 
<dt><b>-Xmultithreaded</b></dt> 
<dd>run the analysis in 2 threads</dd> 
<dt><b>-Xnomergestopstates</b></dt> 
<dd>do not merge stop states</dd> 
<dt><b>-Xdfaverbose</b></dt> 
<dd>generate DFA states in DOT with NFA configs</dd> 
<dt><b>-Xwatchconversion</b></dt> 
<dd>print a message for each NFA before converting</dd> 
<dt><b>-XdbgST</b></dt> 
<dd>put tags at start/stop of all templates in output</dd> 
<dt><b>-Xnfastates</b></dt> 
<dd>for nondeterminisms, list NFA states for each path</dd> 
<dt><b>-Xm</b> <i>m</i></dt> 
<dd>max number of rule invocations during conversion [4]</dd> 
<dt><b>-Xmaxdfaedges</b> <i>m</i></dt> 
<dd>max &quot;comfortable&quot; number of edges for single DFA state [65534]</dd> 
<dt><b>-Xmaxinlinedfastates</b> <i>m</i></dt> 
<dd>max DFA states before table used rather than inlining [60]</dd> 
<dt><b>-Xmaxswitchcaselabels</b> <i>m</i></dt> 
<dd>don't generate switch() statements for dfas bigger than m [300]</dd> 
<dt><b>-Xminswitchalts</b> <i>m</i></dt> 
<dd>don't generate switch() statements for dfas smaller than m [3]</dd> 
<dt><b>-Xsavelexer</b></dt> 
<dd>don't delete temporary lexers generated from combined grammars  </dd>
</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Ludovic Claude &lt;ludovic.claude@laposte.net&gt;</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-java/">java</a></b>(1), <b>runantlr</b>(1), <b>http://www.antlr.org/</b></p>
