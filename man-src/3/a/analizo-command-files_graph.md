---
title: "Analizo::Command::files_graph(3)"
name: "analizo-command-files_graph"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-files_graph/"
description: "analizo-files-graph – dependency graph generator among files"
---

<p>analizo-files-graph – dependency graph generator among files</p> <h2>USAGE</h2>
<pre>  analizo files-graph [OPTIONS] &lt;input&gt; [&lt;input&gt; [&lt;input&gt; ...]]
</pre> <h2>DESCRIPTION</h2>
<p>analizo files-graph reads the dependency information from one or more source code directories passed as arguments, and produces as output the graph of dependencies between the files of the software in the <b>graphviz</b>(1) format.</p>
<p>analizo files-graph is part of the analizo suite and was implemented to represent the old analizo dsm output tool in a textual format, as the dsm tool is going to be removed from analizo suite. The dependency graph includes relationships among files including function calls, inheritances and attribute use.</p>
<p>analizo files-graph is part of the analizo suite.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt>&lt;input&gt;...</dt> 
<dd>The input directories (or files) with source code to be processed. <p>Although you can pass individual files as input, this tool is more useful if you pass entire source directories.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--output &lt;file&gt;, -o &lt;file&gt;</dt> 
<dd>Use a file as output</dd>
</dl> <h2>VIEWING THE GRAPH</h2>
<p>See <b>analizo-graph(1)</b>.</p> <h2>READING THE GRAPH</h2>
<p>See <b>analizo-graph(1)</b>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dotty/">dotty</a>(1)</b>, <b><a href="/docs/linux/man/1-dot/">dot</a>(1)</b>, <b><a href="/docs/linux/man/1-neato/">neato</a>(1)</b>, <b>analizo(1)</b></p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
