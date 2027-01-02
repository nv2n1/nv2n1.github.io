---
title: "mapsembler2_kissreads_graph(1)"
name: "mapsembler2_kissreads_graph"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapsembler2_kissreads_graph/"
description: "mapsembler2_kissreads_graph – maps the provided reads on the graph"
---

<p>mapsembler2_kissreads_graph – maps the provided reads on the graph</p> <h2>SYNOPSIS</h2>
<pre><code>mapsembler2_kissreads_graph input_graph &lt;readsC1.fasta/fastq[.gz]&gt; [&lt;readsC2.fasta/fastq[.gz]&gt; [&lt;readsC3.fasta/fastq[.gz] ...] -M -t type [-k value] [-c min_coverage] [-d max_substitutions] [-o name] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>mapsembler2_kissreads_graph maps the provided reads on the graph With option &quot;-t coverage&quot;: outputs an equivalent graph removing uncovered edges and adding:</p>
<dl> 
 
<dd>for each node: the coverage per sample and per position</dd> 
 
<dd>for each edge: the number of mapped reads per sample using this edge</dd>
</dl>
<p>With option &quot;-t modify&quot;: outputs the same simplified graph:</p>
<dl> 
 
<dd>removing low covered edges and nodes (less that min_coverage) then phasing simple non branching paths</dd>
</dl>
<p>If <b>-M</b> option is specified, the input is considered as a Mapsembler output - thus composed of multiple independent graphes</p> <h2>OPTIONS</h2> <h3>MANDATORY</h3>
<p><b>-t</b> &lt;type&gt;</p>
<dl> 
 
<dd>&quot;c&quot; &quot;coverage&quot;</dd> 
 
<dd>&quot;m&quot; &quot;modify&quot;</dd>
</dl> <h3>OPTIONAL</h3>
<p><b>-M</b>: the input is considered as a Mapsembler output</p>
<p><b>-o</b> file_name: write obtained graph. Default: standard output</p>
<p><b>-k</b> size_seed: will use seeds of length size_seed. Default: 25.</p>
<p><b>-c</b> min_coverage: Will consider an edge as coherent if coverage (number of reads from all sets using this edge) is at least min_coverage. Default: 2</p>
<p><b>-d</b> max_substitutions: Will map a read on the graph with at most max_substitutions substitutions. Default: 1</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
