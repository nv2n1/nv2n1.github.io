---
title: "prequel(1)"
name: "prequel"
section: "1"
letter: "p"
url: "/docs/linux/man/1-prequel/"
description: "prequel – Compute marginal probability distributions for bases at ancestral"
---

<p>prequel – Compute marginal probability distributions for bases at ancestral</p> <h2>DESCRIPTION</h2>
<p>Compute marginal probability distributions for bases at ancestral nodes in a phylogenetic tree, using the tree model defined in tree.mod (may be produced with phyloFit). These distributions are computed using the sum-product algorithm, assuming independence of sites.</p>
<p>Currently, indels are not treated probabilistically (hence the &quot;largely&quot;) but are reconstructed by parsimony, also assuming site independence. Specifically, each base is assumed to have been inserted on the branch leading to the last common ancestor (LCA) of all species that have actual bases (as opposed to alignment gaps or missing data) at a given site; gaps in descendant species are assumed to have arisen (parsimoniously) from deletions. When this LCA is either the left or right child of the root, insertions on one branch cannot be distinguished from deletions on the other. We conservatively assume that the base was present at the root and was subsequently deleted. (Note that this will produce an upward bias on the length of the sequence at the root.) Output is to files of the form outroot.XXX.probs, where XXX is the name of an ancestral node in the tree. These nodes may be named explicitly in tree.mod. Any ancestral node that is left unnamed will be given a name that is a concatenation of two names, belonging to arbitrarily selected leaves of each subtree beneath the node (see below).</p> <h2>EXAMPLE</h2>
<p>Given a multiple alignment in a file called &quot;mammals.fa&quot; and a tree model called &quot;mytree.mod&quot; (see phyloFit), reconstruct all ancestral sequences:</p>
<dl> 
 
<dd>prequel mammals.fa mytree.mod anc</dd>
</dl>
<p>If the TREE definition in mytree.mod has labeled ancestral nodes, e.g.,</p>
<dl> 
 
<dd>TREE: ((human:0.101627,chimp:0.149870)primate:0.035401,(mouse:0.280291,rat:0.157212)rodent:0.035401)mammal;</dd>
</dl>
<p>then output will be to files named &quot;anc.primate.probs&quot;, &quot;anc.rodent.probs&quot;, and &quot;anc.mammal.probs&quot;. (See http://evolution.genetics.washington.edu/phylip/newicktree.html) If instead the ancestral nodes are unlabeled, e.g.,</p>
<dl> 
 
<dd>TREE: ((human:0.101627,chimp:0.149870):0.035401,(mouse:0.280291,rat:0.157212):0.035401);</dd>
</dl>
<p>then names will be created by concatenating leaf names, e.g., &quot;anc.human-chimp.probs&quot;, &quot;anc.mouse-rat.probs&quot;, and &quot;anc.human-mouse.probs&quot;.</p>
<p>Each output file will consist of a row for each position in the sequence and a column for each base, with the (i,j)th value giving the probability of base j at position i. For example,</p>
<dl> 
 
<dd>#p(A)</dd> 
 
<dd>p(C) p(G) p(T)</dd> 
 
<dd>0.001449</dd> 
 
<dd>0.000039 0.998460 0.000052</dd> 
 
<dd>0.998150</dd> 
 
<dd>0.000065 0.001755 0.000030</dd> 
 
<dd>0.000427</dd> 
 
<dd>0.271307 0.000599 0.727668</dd> 
 
<dd>0.001449</dd> 
 
<dd>0.000039 0.998460 0.000052</dd> 
 
<dd>0.025826</dd> 
 
<dd>0.000179 0.973813 0.000182</dd> 
 
<dd>...</dd>
</dl>
<p>By default, no row is reported for bases inferred not to have been present at an ancestral node, so the number of rows will generally be smaller than the number of columns in the input alignment. However, if you wish to maintain a correspondence between row number and alignment column, you can use the <b>--keep-gaps</b> option, which will cause &quot;padding&quot; rows to be included in the output, e.g.,</p>
<dl> 
 
<dd>#p(A)</dd> 
 
<dd>p(C) p(G) p(T)</dd>
</dl>
<dl> 
<dt>0.998150</dt> 

<dd>0.000065 0.001755 0.000030</dd></dl>
<dl> 
<dt>0.001449</dt> 

<dd>0.000039 0.998460 0.000052</dd></dl>
<dl> 
<dt>0.125811</dt> 

<dd>0.000393 0.873431 0.000365</dd> 
 
<dd>-</dd> 
 
<dd>-</dd> 
 
<dd>-</dd> 
 
<dd>0.004878 0.018097 0.118851 0.858174</dd> 
 
<dd>0.000030 0.001637 0.000064 0.998269</dd> 
 
<dd>...</dd></dl>
<p>The output files produced by prequel can get quite large. They can be encoded in a compact binary form using pbsEncode, e.g.,</p>
<dl> 
 
<dd>pbsEncode anc.human-mouse.probs codefile &gt; anc.human-mouse.bin</dd>
</dl>
<p>although this encoding results in some loss of precision. Encoded files can be decoded using pbsDecode, e.g.,</p>
<dl> 
 
<dd>pbsDecode anc.human-mouse.bin codefile &gt; anc.human-mouse.probs</dd>
</dl>
<p>For maximum efficiency, encode ancestral reconstructions on the fly using the <b>--encode</b> option to prequel, e.g.,</p>
<dl> 
 
<dd>prequel <b>--encode</b> codefile mammals.fa mytree.mod anc</dd>
</dl>
<p>Prequel can also be useful in optimizing a code based on training data. The <b>--suff-stats</b> option produces a more compact output file, which can then be fed to pbsTrain, e.g.,</p>
<dl> 
 
<dd>prequel <b>--suff-stats</b> mammals.fa mytree.mod training pbsTrain training.stats &gt; mammals.code</dd>
</dl> <h2>OPTIONS</h2>
<p><b>--seqs</b>, <b>-s</b> &lt;seqlist&gt;</p>
<dl> 
<dt>Only produce output for specified sequences.</dt> 
<dd>Argument should be comma-separated list of names of ancestral nodes.</dd>
</dl>
<p><b>--exclude</b>, <b>-x</b> (for use with <b>--seqs</b>) Exclude rather than include specified sequences.</p>
<p><b>--keep-gaps</b>, <b>-k</b></p>
<dl> 
<dt>Retain gaps in output, as described above.</dt> 

</dl>
<p><b>--no-probs</b>, <b>-n</b></p>
<dl> 
<dt>Instead of reporting a probability distribution for each ancestral</dt> 
<dd>base, output the base with the maximum posterior probability. Output will be in FASTA format to files having suffix &quot;.fa&quot; rather than &quot;.probs&quot;. If used with <b>--keep-gaps</b>, gap characters ('-') will appear in reconstructed sequences.</dd>
</dl>
<p><b>--suff-stats</b>, <b>-S</b></p>
<dl> 
 
<dd>Output a table of probability vectors and counts, pooling together all nodes of the tree (or a subset defined by <b>--seqs</b>). Produces a file that can be used for code estimation by pbsTrain. Output file will have suffix &quot;.stats&quot;.</dd>
</dl>
<p><b>--encode</b>, <b>-e</b> &lt;code_file&gt; Encode probabilities using given code and output as binary files. Output files will have suffix &quot;.bin&quot; rather than &quot;.probs&quot;</p>
<p><b>--msa-format</b>, <b>-i</b> FASTA|PHYLIP|MPM|MAF|SS</p>
<dl> 
 
<dd>Alignment format (default is to guess format from file content). Note that the program msa_view can be used for conversion.</dd>
</dl>
<p><b>--refseq</b>, <b>-r</b> &lt;fname&gt;</p>
<dl> 
 
<dd>(for use with <b>--msa-format</b> MAF) Read the complete text of the reference sequence from &lt;fname&gt; (FASTA format) and combine it with the contents of the MAF file to produce a complete, ordered representation of the alignment. The reference sequence of the MAF file is assumed to be the one that appears first in each block.</dd>
</dl>
<p><b>--gibbs</b>, <b>-G</b> &lt;nsamples&gt;</p>
<dl> 
 
<dd>(experimental) Estimate posterior probabilities by Gibbs sampling rather than by the sum-product algorithm. Sample each sequence &lt;nsamples&gt; times and estimate posterior probabilities as fraction of times each base appeared at each position. This option is used by default if a dinucleotide or trinucleotide model is given (exact inference not possible). NOT YET IMPLEMENTED</dd>
</dl>
<p><b>--help</b>, <b>-h</b></p>
<dl> 
 
<dd>Produce this help message.</dd>
</dl>
