---
title: "phastMotif(1)"
name: "phastmotif"
section: "1"
letter: "p"
url: "/docs/linux/man/1-phastmotif/"
description: "phastMotif – Predicts motifs from a set of multiple alignments. Uses"
---

<p>phastMotif – Predicts motifs from a set of multiple alignments. Uses</p> <h2>DESCRIPTION</h2>
<p>Predicts motifs from a set of multiple alignments. Uses an EM algorithm similar to that of MEME, but a motif is defined by phylogenetic models rather than multinomial distributions. The specified multiple alignments may actually be single sequences (see <b>-m</b>). Various parameters control the strategy for initialization (see below). Currently, the F81 substitution model is assumed.</p> <h2>USAGE</h2>
<p>phastMotif [-t &lt;treefile&gt;] [OPTIONS] &lt;msa_list&gt;</p> <h2>OPTIONS</h2>
<p><b>-t</b> &lt;file&gt; (Required unless <b>-m</b> or <b>-p</b>) Use specified tree topology for all phylogenetic models (Newick format).</p>
<dl> 
<dt><b>-i</b> &lt;fmt&gt;</dt> 
<dd>Input format for alignment. May be FASTA, PHYLIP, MPM, SS, or MAF (default FASTA).</dd>
</dl>
<p><b>-b</b> &lt;file&gt; Read background model from specified file (.mod format).</p>
<dl> 
 
<dd>By default, the background model is estimated in a preprocessing step, by pooling all data.</dd>
</dl>
<dl> 
<dt><b>-s</b></dt> 
<dd>Estimate a separate background model for each multiple alignment. (Not yet implemented.)</dd>
</dl>
<p><b>-k</b> &lt;size&gt; Learn motifs of the specified size (default is 10).</p>
<dl> 
<dt><b>-B</b> &lt;n&gt;</dt> 
<dd>Report best &lt;n&gt; motifs (default 3).</dd> 
<dt><b>-m</b></dt> 
<dd>MEME mode. Use multinomial rather than phylogenetic models. Causes multiple alignments to be ignored <b>--</b> any gaps are discarded and all sequences are assumed independent.</dd>
</dl>
<p><b>-d</b> &lt;+lst&gt; Use the discriminative training method of Segal et al. (RECOMB'02), rather than EM. The specified list</p>
<dl> 
 
<dd>should contain the filenames from msa_list that are to be considered *positive* examples (containing the desired motif); all others will be considered negative examples. Can be used with or without <b>-m</b>. <b>-p</b> Use &quot;profile&quot; models rather than phylogenetic models (characters in each alignment column assumed independent). The resulting model is a hybrid of the full model and MEME's model. Essentially, it uses the multiple alignments but not the phylogeny. NOT YET IMPLEMENTED. <b>-n</b> &lt;n&gt; Perform &lt;n&gt; random restarts and report the motif with highest likelihood. Default number is 10. Ignored with <b>-I</b>, <b>-P</b>, and <b>-R</b> unless <b>-S</b> is specified (see below).</dd>
</dl>
<p><b>-I</b> &lt;mlst&gt; Run the algorithm after a &quot;soft&quot; initialization with</p>
<dl> 
 
<dd>each of the consensus sequences in the specified list. At each position, &lt;pc&gt; pseudocounts (see <b>-c</b>) are given to the consensus base and 1 pseudocount to all other bases. Each string must have length at most equal to the size of the motif. If shorter, it is used as a &quot;seed&quot; for a motif, with flanking positions treated as wildcards. <b>-P</b> &lt;x,y&gt; Initialize with the x most prevalent y-tuples. A soft initialization is performed, as above. If y is less than the motif size, y-tuples are used as a &quot;seed&quot; for a motif, as above. <b>-R</b> &lt;x,y&gt; Initialize with a random sample of x y-tuples. A soft initialization is performed, as above. If y is less than the motif size, y-tuples are used as a &quot;seed&quot; for a motif, as above. <b>-w</b> &lt;n&gt; (for use with <b>-I</b>, <b>-P</b>, <b>-R</b>) Winnow initialization sequences to the top &lt;n&gt; based on the unmaximized likelihood.</dd>
</dl>
<dl> 
<dt><b>-c</b> &lt;pc&gt;</dt> 
<dd>(for use with <b>-I</b>, <b>-P</b>, <b>-R</b>) Number of pseudocounts for consensus bases (default 5). <b>-S</b> (for use with <b>-I</b>, <b>-P</b>, <b>-R</b>) Instead of doing a deterministic initialization based on a consensus sequence, sample parameters from a Dirichlet distribution defined by the pseudocounts (see <b>-c</b>). In this case, random restarts are performed, as specified by <b>-n</b>.</dd>
</dl>
<p><b>-o</b> &lt;pref&gt; Use the specified prefix for all output files (dflt. &quot;phastm&quot;). <b>-H</b> Produce HTML formatted output, in addition to ordinary output. One file is produced per predicted motif, as well as a single HTML-formatted summary file.</p>
<dl> 
<dt><b>-D</b></dt> 
<dd>Produce a BED file with predicted motifs, for use in the UCSC browser. Currently, sequence names must be formatted such as &quot;chr10:102553847-102554897+&quot;, with the final '+' or '-' indicating strand.</dd> 
<dt><b>-x</b></dt> 
<dd>(For use with <b>-H</b> or <b>-D</b>) Suppress ordinary output to stdout.</dd> 
<dt><b>-h</b></dt> 
<dd>Print this help message.</dd>
</dl>
