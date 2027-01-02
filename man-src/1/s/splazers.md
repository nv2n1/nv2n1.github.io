---
title: "splazers(1)"
name: "splazers"
section: "1"
letter: "s"
url: "/docs/linux/man/1-splazers/"
description: "splazers – Split-map read sequences"
---

<p>splazers – Split-map read sequences</p> <h2>SYNOPSIS</h2>
<pre><code>splazers [OPTIONS] &lt;GENOME FILE&gt; &lt;READS FILE&gt;
splazers [OPTIONS] &lt;GENOME FILE&gt; &lt;READS FILE 1&gt; &lt;READS FILE 2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>SplazerS uses a prefix-suffix mapping strategy to split-map read sequences.If a SAM file of mapped reads is given as input, all unmapped but anchoredreads are split-mapped onto anchoring target regions (specify option -an),if a Fasta/q file of reads is given, reads are split-mapped onto the wholereference sequence.</p>
<p>(c) Copyright 2010 by Anne-Katrin Emde.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>ARGUMENT 0</b> <i>INPUT_FILE</i></dt> 
<dd>A reference genome file. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>READS</b> List of <i>INPUT_FILE</i>'s</dt> 
<dd>Either one (single-end) or two (paired-end) read files. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Main Options::</h3>
<dl> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Change output filename. Default: &lt;<i>READS FILE</i>&gt;.result.</dd> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>only compute forward matches</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>only compute reverse complement matches</dd> 
<dt><b>-i</b>, <b>--percent-identity</b> <i>DOUBLE</i></dt> 
<dd>Percent identity threshold. In range [50..100]. Default: <i>92</i>.</dd> 
<dt><b>-rr</b>, <b>--recognition-rate</b> <i>DOUBLE</i></dt> 
<dd>set the percent recognition rate In range [80..100]. Default: <i>99</i>.</dd> 
<dt><b>-pd</b>, <b>--param-dir</b> <i>STRING</i></dt> 
<dd>Read user-computed parameter files in the directory &lt;<i>DIR</i>&gt;.</dd> 
<dt><b>-id</b>, <b>--indels</b></dt> 
<dd>Allow indels. Default: mismatches only.</dd> 
<dt><b>-ll</b>, <b>--library-length</b> <i>INTEGER</i></dt> 
<dd>Paired-end library length. In range [1..inf]. Default: <i>220</i>.</dd> 
<dt><b>-le</b>, <b>--library-error</b> <i>INTEGER</i></dt> 
<dd>Paired-end library length tolerance. In range [0..inf]. Default: <i>50</i>.</dd> 
<dt><b>-m</b>, <b>--max-hits</b> <i>INTEGER</i></dt> 
<dd>Output only &lt;<i>NUM</i>&gt; of the best hits. In range [1..inf]. Default: <i>100</i>.</dd> 
<dt><b>--unique</b></dt> 
<dd>Output only unique best matches (-m 1 -dr 0 -pa).</dd> 
<dt><b>-tr</b>, <b>--trim-reads</b> <i>INTEGER</i></dt> 
<dd>Trim reads to given length. Default: off. In range [14..inf].</dd> 
<dt><b>-mcl</b>, <b>--min-clipped-len</b> <i>INTEGER</i></dt> 
<dd>min. read length for read clipping In range [1..inf]. Default: <i>0</i>.</dd> 
<dt><b>-qih</b>, <b>--quality-in-header</b></dt> 
<dd>quality string in fasta header</dd> 
<dt><b>-ou</b>, <b>--outputUnmapped</b> <i>OUTPUT_FILE</i></dt> 
<dd>output filename for unmapped reads</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>verbose mode</dd> 
<dt><b>-vv</b>, <b>--vverbose</b></dt> 
<dd>very verbose mode</dd>
</dl> <h3>Output Format Options::</h3>
<dl> 
<dt><b>-a</b>, <b>--alignment</b></dt> 
<dd>dump the alignment for each match</dd> 
<dt><b>-pa</b>, <b>--purge-ambiguous</b></dt> 
<dd>purge reads with more than max-hits best matches</dd> 
<dt><b>-dr</b>, <b>--distance-range</b> <i>INTEGER</i></dt> 
<dd>only consider matches with at most NUM more errors compared to the best (default output all)</dd> 
<dt><b>-of</b>, <b>--output-format</b> <i>INTEGER</i></dt> 
<dd>Set output format. 0 = RazerS, 1 = Enhanced Fasta, 2 = Eland, 3 = GFF, 4 = SAM. In range [0..4].</dd> 
<dt><b>-gn</b>, <b>--genome-naming</b> <i>INTEGER</i></dt> 
<dd>Select how genomes are named. 0 = use Fasta id, 1 = enumerate beginning with 1. In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-rn</b>, <b>--read-naming</b> <i>INTEGER</i></dt> 
<dd>Select how reads are named. 0 = use Fasta id, 1 = enumerate beginning with 1. In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-so</b>, <b>--sort-order</b> <i>INTEGER</i></dt> 
<dd>Select how matches are sorted. 0 = read number, 1 = genome position. In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-pf</b>, <b>--position-format</b> <i>INTEGER</i></dt> 
<dd>Select begin/end position numbering (see Coordinate section below). 0 = gap space, 1 = position space. In range [0..1]. Default: <i>0</i>.</dd>
</dl> <h3>Split Mapping Options::</h3>
<dl> 
<dt><b>-sm</b>, <b>--split-mapping</b> <i>INTEGER</i></dt> 
<dd>min. match length for prefix/suffix mapping (to disable split mapping, set to 0) Default: <i>18</i>.</dd> 
<dt><b>-maxG</b>, <b>--max-gap</b> <i>INTEGER</i></dt> 
<dd>max. length of middle gap Default: <i>10000</i>.</dd> 
<dt><b>-minG</b>, <b>--min-gap</b> <i>INTEGER</i></dt> 
<dd>min. length of middle gap (for edit distance mapping about 10% of read length is recommended) Default: <i>0</i>.</dd> 
<dt><b>-ep</b>, <b>--errors-prefix</b> <i>INTEGER</i></dt> 
<dd>max. number of errors in prefix match Default: <i>1</i>.</dd> 
<dt><b>-es</b>, <b>--errors-suffix</b> <i>INTEGER</i></dt> 
<dd>max. number of errors in suffix match Default: <i>1</i>.</dd> 
<dt><b>-gl</b>, <b>--genome-len</b> <i>INTEGER</i></dt> 
<dd>genome length in Mb, for computation of expected number of random matches In range [-inf..10000]. Default: <i>3000</i>.</dd> 
<dt><b>-an</b>, <b>--anchored</b></dt> 
<dd>anchored split mapping, only unmapped reads with mapped mates will be considered, requires the reads to be given in SAM format</dd> 
<dt><b>-pc</b>, <b>--penalty-c</b> <i>INTEGER</i></dt> 
<dd>percent of read length, used as penalty for split-gap Default: <i>2</i>.</dd>
</dl> <h3>Filtration Options::</h3>
<dl> 
<dt><b>-oc</b>, <b>--overabundance-cut</b> <i>INTEGER</i></dt> 
<dd>Set k-mer overabundance cut ratio. In range [0..1].</dd> 
<dt><b>-rl</b>, <b>--repeat-length</b> <i>INTEGER</i></dt> 
<dd>Skip simple-repeats of length &lt;<i>NUM</i>&gt;. In range [1..inf]. Default: <i>1000</i>.</dd> 
<dt><b>-tl</b>, <b>--taboo-length</b> <i>INTEGER</i></dt> 
<dd>Set taboo length. In range [1..inf]. Default: <i>1</i>.</dd> 
<dt><b>-lm</b>, <b>--low-memory</b></dt> 
<dd>decrease memory usage at the expense of runtime</dd>
</dl> <h3>Verification Options:</h3>
<dl> 
<dt><b>-mN</b>, <b>--match-N</b></dt> 
<dd>N matches all other characters. Default: N matches nothing.</dd> 
<dt><b>-ed</b>, <b>--error-distr</b> <i>STRING</i></dt> 
<dd>Write error distribution to <i>FILE</i>.</dd>
</dl>
