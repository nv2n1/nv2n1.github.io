---
title: "ocamldot(1)"
name: "ocamldot"
section: "1"
letter: "o"
url: "/docs/linux/man/1-ocamldot/"
description: "ocamldot – generate dependency graphs of ocaml programs"
---

<p>ocamldot – generate dependency graphs of ocaml programs</p> <h2>SYNOPSIS</h2>
<pre><code>ocamldot [options] &lt;dependency-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>This manual page documents briefly the <b>ocamldot</b> command.</p>
<p><b>ocamldot</b> generates program dependency graphs for ocaml programs. The dependency graph output by ocamldot can be rendered by a separate program, <i>dot</i>.</p>
<p>Ocamldot is designed to process the output of ocamldep. A typical use would be</p>
<p>	ocamldep *.ml | ocamldot &gt; dep.dot</p>
<p>or</p>
<p>	ocamldep *.ml &gt; .depend <br/> ocamldot .depend &gt; dep.dot</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-fullgraph</b></dt> 
<dd>Draw the full graph (default is to draw only the kernel)</dd> 
<dt><b>-landscape</b></dt> 
<dd>Output in landscape format (default is portrait)</dd> 
<dt><b>-lr</b></dt> 
<dd>Draw graph from left to right (default is top to bottom)</dd> 
<dt><b>-r &lt;r&gt;</b></dt> 
<dd>Use <i>&lt;r&gt;</i> as a root in the graph; nodes reachable from <i>&lt;r&gt;</i> will be shown.</dd>
</dl>
<p>The transitive kernel of a dag is the smallest subset of the dag whose transitive closure is the same as the transitive closure of the dag. For example, the kernel of A-&gt;B, A-&gt;C, B-&gt;C is just the two edges A-&gt;B, B-&gt;C.</p>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-ocamldep/">ocamldep</a></b>(1), <b><a href="/docs/linux/man/1-dot/">dot</a>(1)</b></p>
<p><i>http://www.research.att.com/~trevor/ocamldot</i>.</p>
 <h2>AUTHOR</h2>
<p>Trevor Jim &lt;trevor@research.att.com&gt;</p>
