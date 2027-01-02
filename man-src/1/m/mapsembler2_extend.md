---
title: "mapsembler2_extend(1)"
name: "mapsembler2_extend"
section: "1"
letter: "m"
url: "/docs/linux/man/1-mapsembler2_extend/"
description: "mapsembler_extend – extends a DNA sequence of interest given a set of reads, by computing a targeted micro assembly"
---

<p>mapsembler_extend – extends a DNA sequence of interest given a set of reads, by computing a targeted micro assembly</p> <h2>SYNOPSIS</h2>
<pre><code>mapsembler_extend &lt;extrem_kmers.fasta&gt; &lt;readsC1.fasta&gt; [&lt;readsC2.fasta&gt; [&lt;readsC3.fasta] ...] [-t extension_type] [-k value] [-c value] [-g value] [-i index_name] [-o name] [-h]</code></pre><h2>DESCRIPTION</h2>
<p>Mapsembler 2 extends a DNA sequence of interest given a set of reads, by computing a targeted micro assembly.</p> <h2>OPTIONS</h2>
<p><b>-t</b> extension_type. Default: 1</p>
<dl> 
 
<dd>1: a strict sequence: any branching stops the extension</dd> 
 
<dd>2: a consensus sequence: contiging approach</dd> 
 
<dd>3: a strict graph: any branching is conserved in the graph</dd> 
 
<dd>4: a consensus graph: &quot;small&quot; polymorphism is merged, but &quot;large&quot; structures are represented</dd>
</dl>
<p><b>-k</b> size_kmers: Size of the k-mers used duriung the extension phase Default: 31. Accepted range, depends on the compilation (make k=42 for instance)</p>
<p><b>-c</b> min_coverage: a sequence is covered by at least min_coverage coherent reads. Default: 2</p>
<p><b>-g</b> estimated_genome_size: estimation of the size of the genome whose reads come from.</p>
<dl> 
 
<dd>It is in bp, does not need to be accurate, only controls memory usage. Default: 3 billion</dd>
</dl>
<p><b>-x</b> node_len: limit max of nodes length. Default: 40</p>
<p><b>-y</b> graph_max_depth: limit max of graph depth.Default: 10000</p>
<p><b>-i</b> index_name: stores the index files in files starting with this prefix name. Can be re-used latter. Default: &quot;index&quot;</p>
<dl> 
 
<dd>IF THE FILE &quot;index_name.bloom&quot; EXISTS: the index is not re-created</dd>
</dl>
<p><b>-o</b> file_name_prefix: where to write outputs. Default: &quot;res_mapsembler&quot;</p>
<p><b>-p</b> search_mod: kind of prosses Breadth or Depth. Default: Breadth</p>
<p><b>-h</b> prints this message and exit</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
