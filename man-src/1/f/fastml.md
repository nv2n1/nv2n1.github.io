---
title: "fastml(1)"
name: "fastml"
section: "1"
letter: "f"
url: "/docs/linux/man/1-fastml/"
description: "fastml – maximum likelihood ancestral amino-acid sequence reconstruction"
---

<p>fastml – maximum likelihood ancestral amino-acid sequence reconstruction</p> <h2>SYNOPSIS</h2>
<pre><code>fastml [options]</code></pre><h2>DESCRIPTION</h2>
<p>FastML is a bioinformatics tool for the reconstruction of ancestral sequences based on the phylogenetic relations between homologous sequences. FastML runs several algorithms that reconstruct the ancestral sequences with emphasis on an accurate reconstruction of both indels and characters. For character reconstruction the previously described FastML algorithms are used to efficiently infer the most likely ancestral sequences for each internal node of the tree. Both joint and the marginal reconstructions are provided. For indels reconstruction the sequences are first coded according to the indel events detected within the multiple sequence alignment (MSA) and then a state-of-the-art likelihood model is used to reconstruct ancestral indels states. The results are the most probable sequences, together with posterior probabilities for each character and indel at each sequence position for each internal node of the tree. FastML is generic and is applicable for any type of molecular sequences (nucleotide, protein, or codon sequences).</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b> help</dt> 
 
<dt><b>-s</b> sequence input file (for example use <b>-s</b> emySequences/eseq.txt)</dt> 
 
<dt><b>-t</b> tree input file (if tree is not given, a neighbor joining tree is computed).</dt> 
 
<dt><b>-g</b> Assume among site rate variation model (Gamma) [By default the program</dt> 
<dd>will assume an homogeneous model. very fast, but less accurate!]</dd> 
<dt><b>-m</b> model name</dt> 
 
<dt><b>-mj</b> [JTT]</dt> 
 
<dt><b>-ml</b> LG</dt> 
 
<dt><b>-mr</b> mtREV (for mitochondrial genomes)</dt> 
 
<dt><b>-md</b> DAY</dt> 
 
<dt><b>-mw</b> WAG</dt> 
 
<dt><b>-mc</b> cpREV (for chloroplasts genomes)</dt> 
 
<dt><b>-ma</b> Jukes and Cantor (JC) for amino acids</dt> 
 
<dt><b>-mn</b> Jukes and Cantor (JC) for nucleotides</dt> 
 
<dt><b>-mh</b> HKY Model for nucleotides</dt> 
 
<dt><b>-mg</b> nucgtr Model for nucleotides</dt> 
 
<dt><b>-mt</b> tamura92 Model for nucleotides</dt> 
 
<dt><b>-my</b> yang M5 codons model</dt> 
 
<dt><b>-me</b> empirical codon matrix</dt> 

</dl>
<p>Controling the output options:</p>
<dl> 
<dt><b>-x</b> tree file output in Newick format [tree.newick.txt]</dt> 
 
<dt><b>-y</b> tree file output in ANCESTOR format [tree.ancestor.txt]</dt> 
 
<dt><b>-j</b> joint sequences output file [seq.joint.txt]</dt> 
 
<dt><b>-k</b> marginal sequences output file [seq.marginal.txt]</dt> 
 
<dt><b>-d</b> joint probabilities output file [prob.joint.txt]</dt> 
 
<dt><b>-e</b> marginal probabilities output file [prob.marginal.txt]</dt> 
 
<dt><b>-q</b> ancestral sequences output format. (<b>-qc</b> = [CLUSTAL], <b>-qf</b> = FASTA,</dt> 
<dd><b>-qm</b> = MOLPHY, <b>-qs</b> = MASE, <b>-qp</b> = PHLIYP, <b>-qn</b> = Nexus)</dd>
</dl>
<p>Advanced options:</p>
<dl> 
<dt><b>-a</b> Threshold for computing again marginal probabilities [0.9]</dt> 
 
<dt><b>-b</b> Do not optimize branch lengths on starting tree</dt> 
<dd>[by default branches and alpha are ML optimized from the data]</dd> 
<dt><b>-c</b></dt> 
<dd>number of discrete Gamma categories for the gamma distribution [8]</dd> 
<dt><b>-f</b></dt> 
<dd>don't compute Joint reconstruction (good if the branch and bound algorithm takes too much time, and the goal is to compute the marginal reconstruction with Gamma).</dd> 
<dt><b>-z</b></dt> 
<dd>The bound used. <b>-zs</b> - bound based on sum. <b>-zm</b> based on max. <b>-zb</b> [both]</dd> 
<dt><b>-p</b></dt> 
<dd>user alpha parameter of the gamma distribution [if alpha is not given, alpha and branches will be evaluated from the data (override <b>-b</b>)</dd>
</dl>
