---
title: "Analizo::Command::graph(3)"
name: "analizo-command-graph"
section: "3"
letter: "a"
url: "/docs/linux/man/3-analizo-command-graph/"
description: "analizo-graph – dependency graph generator"
---

<p>analizo-graph – dependency graph generator</p> <h2>USAGE</h2>
<pre>  analizo graph [OPTIONS] &lt;input&gt; [&lt;input&gt; [&lt;input&gt; ...]]
</pre> <h2>DESCRIPTION</h2>
<p>analizo graph reads the dependency information from one or more source code directories passed as arguments, and produces as output the graph of dependencies between the modules of the software in the <b>graphviz</b>(1) format.</p>
<p>analizo graph is part of the analizo suite.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt>&lt;input&gt;...</dt> 
<dd>The input directories (or files) with source code to be processed. <p>Although you can pass individual files as input, this tool is more useful if you pass entire source directories. If you pass just a couple of files, their dependencies on modules that are not declared and/or implemented in those files will not be calculated.</p> </dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt>--omit &lt;functions&gt;</dt> 
<dd>Omit the given functions from the call graph. Multiple function names may be given separated by commas.</dd> 
<dt>--cluster</dt> 
<dd>Cluster the functions into files, so you can see in which files are the calling and called functions.</dd> 
<dt>--modules</dt> 
<dd>Group the functions by modules (files or OO classes), and only represent calls between modules. This is useful to see the dependencies between the modules of the program, instead of focusing on specific functions. The arrows between the modules will be labelled with a number that represents the number of different places in which the calling module calls functions in the called module (i.e. how many times module A calls module B). <p>It doesn't make much sense to use --modules together with --cluster.</p> </dd> 
<dt>--extractor &lt;extractor&gt;</dt> 
<dd>Define which extractor method use to parse the source code. Currently &quot;Doxyparse&quot; is the only extractor available. Default is Doxyparse.</dd> 
<dt>--output &lt;file&gt;, -o &lt;file&gt;</dt> 
<dd>Use a file as output</dd>
</dl> <h2>VIEWING THE GRAPH</h2>
<p>To view the generated graph, pipe analizo's output to one of the Graphviz tools. You can use <b><a href="/docs/linux/man/1-dotty/">dotty</a>(1)</b> to display the graph in a X11 window:</p>

<pre>  $ analizo graph src/ | dotty -
</pre>
<p>You can also generate a file to print or include in a document by using the <b><a href="/docs/linux/man/1-dot/">dot</a>(1)</b>.</p>
<p>To generate a PNG image called <i>graph.png</i>:</p>

<pre>  $ analizo graph src/ | dot -Tpng -ograph.png -
</pre>
<p>To generate a PostScript version of the dependency graph for printing, you can also use the <b>dot</b>. For example, to generate a dependency graph in the file <i>graph.ps</i> fitting everything on a US letter size page in landscape mode, try</p>

<pre>  $ analizo graph src/ | dot -Grotate=90 -Gsize=11,8.5 -Tps -o graph.ps
</pre>
<p>Sometimes, the graph will fit better if the dependencies arrows go from left to right instead of top to bottom. The <b>dot</b> option <b>-Grankdir=LR</b> will do that:</p>

<pre>  $ analizo graph src/ | dot -Gsize=8.5,11 -Grankdir=LR -Tps -o graph.ps
</pre>
<p>For large software, the graph may end up too small to comfortably read. If that happens, try N-up printing:</p>

<pre>  $ analizo graph src/ | dot -Gpage=8.5,11 -Tps -o graph.ps
</pre>
<p>You can also try playing with other <b>dot</b> options such as <b>-Gratio</b>, or for a different style of graph, try using <b>neato</b> instead of <b>dot</b>. See the Graphviz documentation for more information about the various options available for customizing the style of the graph.</p> <h2>READING THE GRAPH</h2>
<p>When generating a graph in the function level (i.g. without the <i>--modules</i> option), function calls are displayed as solid arrows. A dotted arrow means that the function the arrow points from takes the address of the function the arrow points to; this typically indicates that the latter function is being used as a callback.</p>
<p>When the <i>--modules</i> option is on, then there are only solid arrows. An arrow from <i>A</i> to <i>B</i> means that <i>A</i> depends on <i>B</i>.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/1-dotty/">dotty</a>(1)</b>, <b><a href="/docs/linux/man/1-dot/">dot</a>(1)</b>, <b><a href="/docs/linux/man/1-neato/">neato</a>(1)</b>, <b>analizo(1)</b></p> <h2>COPYRIGHT AND AUTHORS</h2>
<p>See <b>analizo(1)</b>.</p>
