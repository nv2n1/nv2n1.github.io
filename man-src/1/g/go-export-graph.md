---
title: "go-export-graph(1)"
name: "go-export-graph"
section: "1"
letter: "g"
url: "/docs/linux/man/1-go-export-graph/"
description: "go-export-graph.pl – exports a graph"
---

<p>go-export-graph.pl – exports a graph</p> <h2>SYNOPSIS</h2>
<pre><code>  go-export-graph.pl -w png ontology/gene_ontology.obo | display -
  go-export-graph.pl ontology/gene_ontology.obo 'acc' GO:0007610
  go-export-graph.pl ontology/so.obo 'name' 'protein'</code></pre><h2>DESCRIPTION</h2>
<p>exports a graph as an indented ascii tree, PNG or OBO file</p> <h2>ARGUMENTS</h2>
<p>after the file name you can optionally specify query constraint pairs; eg</p>

<pre> acc GO:0007610
 name 'cysteine biosynthesis'
</pre> <h2>OPTIONS</h2>
<p><i>-w EXPORT_FORMAT</i></p>
<p>one of <b>text</b>, <b>obo</b> or <b>png</b></p> <h3>-use_cache</h3>
<p>If this switch is specified, then caching mode is turned on.</p>
<p>With caching mode, the first time you parse a file, then an additional file will be exported in a special format that is fast to parse. This file will have the same filename as the original file, except it will have the &quot;.cache&quot; suffix.</p>
<p>The next time you parse the file, this program will automatically check for the existence of the &quot;.cache&quot; file. If it exists, and is more recent than the file you specified, this is parsed instead. If it does not exist, it is rebuilt.</p> <h3>DOCUMENTATION</h3>
<p>&lt;http://www.godatabase.org/dev&gt;</p> <h3>SEE ALSO</h3>
<p>go2fmt.pl</p>
