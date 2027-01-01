---
title: "cup(1)"
name: "cup"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cup/"
description: "cup – LALR parser generator for Java(tm)"
---

<p>cup – LALR parser generator for Java(tm)</p> <h2>SYNOPSIS</h2>
<pre><code>cup [options] &lt;file</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>cup</b> command. This manual page was written for the Debian GNU/Linux distribution (but may be used by others), because the original program does not have a manual page. Instead, it has documentation in HTML format; see <i>/usr/share/doc/cup/manual.html</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-package name</b></dt> 
<dd>specify package generated classes go in [default none].</dd> 
<dt><b>-parser name</b></dt> 
<dd>specify parser class name [default &quot;parser&quot;].</dd> 
<dt><b>-symbols name</b></dt> 
<dd>specify name for symbol constant class [default &quot;sym&quot;]</dd> 
<dt><b>-nonterms</b></dt> 
<dd>put non terminals in symbol constant class.</dd> 
<dt><b>-expect #</b></dt> 
<dd>number of conflicts expected/allowed [default 0].</dd> 
<dt><b>-compact_red</b></dt> 
<dd>compact tables by defaulting to most frequent reduce.</dd> 
<dt><b>-nowarn</b></dt> 
<dd>don't warn about useless productions, etc.</dd> 
<dt><b>-nosummary</b></dt> 
<dd>don't print the usual summary of parse states, etc.</dd> 
<dt><b>-nopositions</b></dt> 
<dd>don't propagate the left and right token position values.</dd> 
<dt><b>-progress</b></dt> 
<dd>print messages to indicate progress of the system.</dd> 
<dt><b>-time</b></dt> 
<dd>print time usage summary.</dd> 
<dt><b>-dump_grammar</b></dt> 
<dd>produce a human readable dump of the symbols and grammar.</dd> 
<dt><b>-dump_states</b></dt> 
<dd>produce a dump of parse state machine.</dd> 
<dt><b>-dump_tables</b></dt> 
<dd>produce a dump of the parse tables</dd> 
<dt><b>-dump</b></dt> 
<dd>produce a dump of all of the above.</dd>
</dl> <h2>SEE ALSO</h2>
<p><b>jlex</b>(1), <b><a href="/docs/linux/man/1-javac/">javac</a></b>(1).</p> <h2>AUTHORS</h2>
<p>The author of CUP is Scott E. Hudson &lt;http://www.cc.gatech.edu/gvu/people/Faculty/Scott.E.Hudson.html&gt;. This manual page was written by Vincent Renardias &lt;vincent@waw.com&gt;, for the Debian GNU/Linux system.</p>
