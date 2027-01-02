---
title: "base_evolve(1)"
name: "base_evolve"
section: "1"
letter: "b"
url: "/docs/linux/man/1-base_evolve/"
description: "base_evolve – Produce a synthetic alignment by simulating evolution according to"
---

<p>base_evolve – Produce a synthetic alignment by simulating evolution according to</p> <h2>DESCRIPTION</h2>
<p>Produce a synthetic alignment by simulating evolution according to a phylogenetic model or a phylo-HMM. Deals with base-substitution only, not indels. If a multiple tree models are given, then an HMM file must be given showing how to transition between them.</p> <h2>EXAMPLE</h2>
<dl> 
 
<dd>base_evolve <b>--nsites</b> 500 mytree.mod &gt; simulated.fa</dd> 
 
<dd>base_evolve <b>--nsites</b> 500 simple-gene.hmm tree1.mod tree2.mod \ tree3.mod <b>--features</b> simulated2.gff <b>--catmap</b> simple-gene.cm \ &gt; simulated2.fa</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--nsites</b>, <b>-n</b> &lt;nsites&gt; Generate an alignment with &lt;nsites&gt; columns. Default is 1000.</p>
<p><b>--msa-format</b>, <b>-o</b> FASTA|PHYLIP|MPM|SS</p>
<dl> 
<dt>Output alignment in specified format.</dt> 
<dd>Default is FASTA.</dd>
</dl>
<p><b>--features</b>, <b>-f</b> &lt;out.gff&gt; (for use with a phylo-HMM) Output an annotations file in GFF</p>
<dl> 
 
<dd>reflecting the path through the phylo-HMM.</dd>
</dl>
<p><b>--catmap</b>, <b>-c</b> &lt;map.cm&gt;</p>
<dl> 
<dt>(for use with <b>--features</b>)</dt> 
<dd>Use specified category map to</dd>
<dd>define feature names.</dd></dl>
<p><b>--embed</b>, <b>-e</b> &lt;alt.mod&gt;,&lt;length&gt; Embed an artificial element of the given length in the alignment, drawing columns from &lt;alt.mod&gt;. A single element is embedded in the exact middle of the generated alignment. Useful for testing sensitivity of methods for functional element detection.</p>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Display this help message and exit.</dd>
</dl>
