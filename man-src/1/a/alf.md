---
title: "alf(1)"
name: "alf"
section: "1"
letter: "a"
url: "/docs/linux/man/1-alf/"
description: "alf – Alignment free sequence comparison"
---

<p>alf – Alignment free sequence comparison</p> <h2>SYNOPSIS</h2>
<pre><code>alf [OPTIONS] -i IN.FASTA [-o OUT.TXT]</code></pre><h2>DESCRIPTION</h2>
<p>Compute pairwise similarity of sequences using alignment-free methods in <i>IN.FASTA</i> and write out tab-delimited matrix with pairwise scores to <i>OUT.TXT</i>.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>When given, details about the progress are printed to the screen.</dd>
</dl> <h3>Input / Output:</h3>
<dl> 
<dt><b>-i</b>, <b>--input-file</b> <i>INPUT_FILE</i></dt> 
<dd>Name of the multi-FASTA input file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-o</b>, <b>--output-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Name of the file to which the tab-delimtied matrix with pairwise scores will be written to. Default is to write to stdout. Valid filetype is: <i>.alf[.*]</i>, where * is any of the following extensions: <i>tsv</i> for transparent (de)compression.</dd>
</dl> <h3>General Algorithm Parameters:</h3>
<dl> 
<dt><b>-m</b>, <b>--method</b> <i>STRING</i></dt> 
<dd>Select method to use. One of <i>N2</i>, <i>D2</i>, <i>D2Star</i>, and <i>D2z</i>. Default: <i>N2</i>.</dd> 
<dt><b>-k</b>, <b>--k-mer-size</b> <i>INTEGER</i></dt> 
<dd>Size of the k-mers. Default: <i>4</i>.</dd> 
<dt><b>-mo</b>, <b>--bg-model-order</b> <i>INTEGER</i></dt> 
<dd>Order of background Markov Model. Default: <i>1</i>.</dd>
</dl> <h3>N2 Algorithm Parameters:</h3>
<dl> 
<dt><b>-rc</b>, <b>--reverse-complement</b> <i>STRING</i></dt> 
<dd>Which strand to score. Use <i>both_strands</i> to score both strands simultaneously. One of <i>input</i>, <i>both_strands</i>, <i>mean</i>, <i>min</i>, and <i>max</i>. Default: <i>input</i>.</dd> 
<dt><b>-mm</b>, <b>--mismatches</b> <i>INTEGER</i></dt> 
<dd>Number of mismatches, one of <i>0</i> and <i>1</i>. When <i>1</i> is used, N2 uses the k-mer-neighbour with one mismatch. Default: <i>0</i>.</dd> 
<dt><b>-mmw</b>, <b>--mismatch-weight</b> <i>DOUBLE</i></dt> 
<dd>Real-valued weight of counts for words with mismatches. Default: <i>0.1</i>.</dd> 
<dt><b>-kwf</b>, <b>--k-mer-weights-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Print k-mer weights for every sequence to this file if given. Valid filetype is: <i>.txt</i>.</dd>
</dl> <h2>CONTACT AND REFERENCES</h2>
<dl> 
<dt>For questions or comments, contact:</dt> 
<dd>Jonathan Goeke &lt;goeke@molgen.mpg.de&gt;</dd> 
<dt>Please reference the following publication if you used ALF or the N2 method for your analysis:</dt> 
<dd>Jonathan Goeke, Marcel H. Schulz, Julia Lasserre, and Martin Vingron. Estimation of Pairwise Sequence Similarity of Mammalian Enhancers with Word Neighbourhood Counts. Bioinformatics (2012).</dd> 
<dt>Project Homepage:</dt> 
<dd>https://www.seqan.de/apps/alf</dd>
</dl>
