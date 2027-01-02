---
title: "pxseqgen(1)"
name: "pxseqgen"
section: "1"
letter: "p"
url: "/docs/linux/man/1-pxseqgen/"
description: "pxseqgen – sequence simulator under the GTR model"
---

<p>pxseqgen – sequence simulator under the GTR model</p> <h2>SYNOPSIS</h2>
<pre><code>pxseqgen [OPTIONS]...</code></pre><h2>DESCRIPTION</h2>
<p>Basic sequence simulator under the GTR model. This will take fasta, fastq, phylip, and nexus formats from a file or STDIN.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-t</b>, <b>--treef</b>=<i>FILE</i></dt> 
<dd>input treefile, STDIN otherwise</dd> 
<dt><b>-l</b>, <b>--length</b>=<i>INT</i></dt> 
<dd>length of sequences to generate. default is 1000</dd> 
<dt><b>-b</b>, <b>--basef</b>=<i>Input</i></dt> 
<dd>comma-delimited base freqs in order: A,C,G,T. default is equal</dd> 
<dt><b>-g</b>, <b>--gamma</b>=<i>INT</i></dt> 
<dd>gamma shape value. default is no rate variation</dd> 
<dt><b>-i</b>, <b>--pinvar</b>=<i>FLOAT</i></dt> 
<dd>proportion of invariable sites. default is 0.0</dd> 
<dt><b>-r</b>, <b>--ratemat</b>=<i>Input</i></dt> 
<dd>comma-delimited input values for rate matrix. default is JC69 order: A&lt;-&gt;C,A&lt;-&gt;G,A&lt;-&gt;T,C&lt;-&gt;G,C&lt;-&gt;T,G&lt;-&gt;T</dd> 
<dt><b>-w</b>, <b>--aaratemat</b>=<i>Input</i></dt> 
<dd>comma-delimited amino acid rate matrix. default is all freqs equal order is ARNDCQEGHILKMFPSTWYV</dd>
</dl>
<p><b>-q</b>, <b>--aabasefreq</b>=<i>Input</i> AA frequencies, order: ARNDCQEGHILKMFPSTWYV</p>
<dl> 
<dt><b>-c</b>, <b>--protein</b></dt> 
<dd>run as amino acid</dd> 
<dt><b>-n</b>, <b>--nreps</b>=<i>INT</i></dt> 
<dd>number of replicates</dd> 
<dt><b>-x</b>, <b>--seed</b>=<i>INT</i></dt> 
<dd>random number seed, clock otherwise</dd> 
<dt><b>-a</b>, <b>--ancestors</b></dt> 
<dd>print the ancestral node sequences. default is no use <b>-p</b> for the nodes labels</dd> 
<dt><b>-p</b>, <b>--printnodelabels</b></dt> 
<dd>print newick with internal node labels. default is no</dd> 
<dt><b>-m</b>, <b>--multimodel</b>=<i>Input</i> specify multiple models across tree</dt> 
<dd>input is as follows:</dd> 
<dt>A&lt;-&gt;C,A&lt;-&gt;G,A&lt;-&gt;T,C&lt;-&gt;G,C&lt;-&gt;T,G&lt;-&gt;T,Node#,A&lt;-&gt;C,A&lt;-&gt;G,A&lt;-&gt;T,C&lt;-&gt;G,C&lt;-&gt;T,G&lt;-&gt;T</dt> 
<dd>EX:.3,.3,.3,.3,.3,1,.3,.3,.2,.5,.4</dd> 
<dt><b>-k</b>, <b>--rootseq</b>=<i>STRING</i></dt> 
<dd>set root sequence. default is random (from basefreqs)</dd> 
<dt><b>-o</b>, <b>--outf</b>=<i>FILE</i></dt> 
<dd>output seq file, STOUT otherwise</dd> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>display this help and exit</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>display version and exit</dd> 
<dt><b>-C</b>, <b>--citation</b></dt> 
<dd>display phyx citation and exit</dd>
</dl> <h2>CITATION</h2>
<p>Brown, Joseph W., Joseph F. Walker, and Stephen A. Smith. 2017. Phyx: phylogenetic tools for unix. Bioinformatics 33(12): 1886-1888. https://doi.org/10.1093/bioinformatics/btx063.</p> <h2>AUTHOR</h2>
<p>Written by Joseph F. Walker, Joseph W. Brown, Stephen A. Smith (blackrim)</p> <h2>REPORTING BUGS</h2>
<p>Report bugs to: &lt;https://github.com/FePhyFoFum/phyx/issues&gt; phyx home page: &lt;https://github.com/FePhyFoFum/phyx&gt;</p> <h2>COPYRIGHT</h2>
<p>Copyright © 2015-2024 FePhyFoFum License GPLv3</p>
