---
title: "hmm_train(1)"
name: "hmm_train"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hmm_train/"
description: "hmm_train – Estimate the transition probabilities of an HMM, based on multiple -g <gff_fname_list> [OPTIONS] > out.hmm"
---

<p>hmm_train – Estimate the transition probabilities of an HMM, based on multiple <b>-g</b> &lt;gff_fname_list&gt; [OPTIONS] &gt; out.hmm</p> <h2>DESCRIPTION:</h2>
<p>Estimate the transition probabilities of an HMM, based on multiple alignments, sequence annotations, and a category map.</p> <h2>OPTIONS</h2> <h3>required options</h3>
<p><b>-m</b> &lt;msa_fname_list&gt;</p>
<dl> 
 
<dd>List of multiple sequence alignment files. Currently, in testing mode, the list must be of length one.</dd>
</dl>
<p><b>-c</b> &lt;category_map_fname&gt;</p>
<dl> 
 
<dd>File defining mapping of feature types to category numbers.</dd>
</dl>
<p><b>-g</b> &lt;gff_fname_list&gt;</p>
<dl> 
 
<dd>Files in GFF defining sequence features to be used in labeling sites. Frame of reference of feature indices is determined feature-by-feature according to</dd>
</dl>
<dl> 
<dt>'seqname' attribute.</dt> 
<dd>Filenames must correspond in number and order</dd>
<dd>to the elements of &lt;msa_fname_list&gt;.</dd></dl> <h3>alignment options</h3>
<p><b>-M</b> &lt;msa_length_list&gt;</p>
<dl> 
 
<dd>(Mutually exclusive with <b>-m</b>) Assume alignments of the specified lengths (comma-separated list) and do not not attempt to map the coordinates in the specified GFFs (assume they are in the desired coordinate frame). This option allows an HMM to be trained directly from GFFs, without alignments. Not permitted with <b>-I</b>.</dd>
</dl>
<p><b>-i</b> PHYLIP|FASTA|MPM|SS</p>
<dl> 
 
<dd>(default SS) Alignment format.</dd>
</dl>
<p><b>-R</b> &lt;tag&gt;</p>
<dl> 
 
<dd>Before estimating transition probabilities, group features by &lt;tag&gt; (e.g., &quot;transcript_id&quot; or &quot;exon_id&quot;) and reverse complement segments of the alignment corresponding to groups on the reverse strand. Groups must be non-overlapping (see refeature <b>--unique</b>).</dd>
</dl> <h3>indel options</h3>
<p><b>-I</b> &lt;indel_cat_list&gt;</p>
<dl> 
<dt>Model indels for specified categories.</dt> 
<dd>To have</dd>
<dd>nonzero probability for the states corresponding to a specified category range, indels must be &quot;clean&quot; (nonoverlapping), must be assignable by parsimony to a single branch in the phylogenetic tree, and must have lengths that are exact multiples of the category range size. Avoid <b>-G</b> with this option. If used in training mode, requires <b>-T</b>.</dd></dl>
<p><b>-t</b> &lt;tree_fname&gt;</p>
<dl> 
 
<dd>Use the specified tree topology when training for indels.</dd>
</dl>
<p><b>-n</b> &lt;nseqs&gt;</p>
<dl> 
 
<dd>Train an indel model for &lt;nseqs&gt; sequences, despite that the training alignment has a different number. All (non-trivial) gap patterns are assumed to be equally frequent.</dd>
</dl> <h3>other options</h3>
<p><b>-q</b></p>
<dl> 
 
<dd>Proceed quietly (without updates to stderr).</dd>
</dl>
<p><b>-h</b></p>
<dl> 
 
<dd>Print this help message and exit.</dd>
</dl>
