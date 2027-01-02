---
title: "razers(1)"
name: "razers"
section: "1"
letter: "r"
url: "/docs/linux/man/1-razers/"
description: "razers – Fast Read Mapping with Sensitivity Control"
---

<p>razers – Fast Read Mapping with Sensitivity Control</p> <h2>SYNOPSIS</h2>
<pre><code>razers [OPTIONS] &lt;GENOME FILE&gt; &lt;READS FILE&gt;
razers [OPTIONS] &lt;GENOME FILE&gt; &lt;MP-READS FILE1&gt; &lt;MP-READS FILE2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>RazerS is a versatile full-sensitive read mapper based on a k-mer counting filter. It supports single and paired-end mapping, and optimally parametrizes the filter based on a user-defined minimal sensitivity. See <i>https://www.seqan.de/apps/razers3?P for more information.</i></p>
<p>Input to RazerS is a reference genome file and either one file with single-end reads or two files containing left or right mates of paired-end reads. Use - to read single-end reads from stdin.</p>
<p>(c) Copyright 2009 by David Weese.</p> <h2>REQUIRED ARGUMENTS</h2>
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
</dl> <h3>Main Options:</h3>
<dl> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>Map reads only to forward strands.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Map reads only to reverse strands.</dd> 
<dt><b>-i</b>, <b>--percent-identity</b> <i>DOUBLE</i></dt> 
<dd>Percent identity threshold. In range [50..100]. Default: <i>92</i>.</dd> 
<dt><b>-rr</b>, <b>--recognition-rate</b> <i>DOUBLE</i></dt> 
<dd>Percent recognition rate. In range [80..100]. Default: <i>99</i>.</dd> 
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
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Change output filename (use - to dump to stdout in razers format). Default: &lt;<i>READS FILE</i>&gt;.razers. Valid filetypes are: <i>.razers</i>, <i>.gff</i>, <i>.fasta</i>, <i>.fa</i>, and <i>.eland</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-vv</b>, <b>--vverbose</b></dt> 
<dd>Very verbose mode.</dd>
</dl> <h3>Output Format Options:</h3>
<dl> 
<dt><b>-a</b>, <b>--alignment</b></dt> 
<dd>Dump the alignment for each match (only <i>razer</i> or <i>fasta</i> format).</dd> 
<dt><b>-pa</b>, <b>--purge-ambiguous</b></dt> 
<dd>Purge reads with more than &lt;<i>max-hits</i>&gt; best matches.</dd> 
<dt><b>-dr</b>, <b>--distance-range</b> <i>INTEGER</i></dt> 
<dd>Only consider matches with at most NUM more errors compared to the best. Default: output all.</dd> 
<dt><b>-gn</b>, <b>--genome-naming</b> <i>INTEGER</i></dt> 
<dd>Select how genomes are named (see Naming section below). In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-rn</b>, <b>--read-naming</b> <i>INTEGER</i></dt> 
<dd>Select how reads are named (see Naming section below). In range [0..2]. Default: <i>0</i>.</dd> 
<dt><b>-so</b>, <b>--sort-order</b> <i>INTEGER</i></dt> 
<dd>Select how matches are sorted (see Sorting section below). In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-pf</b>, <b>--position-format</b> <i>INTEGER</i></dt> 
<dd>Select begin/end position numbering (see Coordinate section below). In range [0..1]. Default: <i>0</i>.</dd>
</dl> <h3>Filtration Options:</h3>
<dl> 
<dt><b>-s</b>, <b>--shape</b> <i>STRING</i></dt> 
<dd>Manually set k-mer shape. Default: <i>11111111111</i>.</dd> 
<dt><b>-t</b>, <b>--threshold</b> <i>INTEGER</i></dt> 
<dd>Manually set minimum k-mer count threshold. In range [1..inf].</dd> 
<dt><b>-oc</b>, <b>--overabundance-cut</b> <i>INTEGER</i></dt> 
<dd>Set k-mer overabundance cut ratio. In range [0..1].</dd> 
<dt><b>-rl</b>, <b>--repeat-length</b> <i>INTEGER</i></dt> 
<dd>Skip simple-repeats of length &lt;<i>NUM</i>&gt;. In range [1..inf]. Default: <i>1000</i>.</dd> 
<dt><b>-tl</b>, <b>--taboo-length</b> <i>INTEGER</i></dt> 
<dd>Set taboo length. In range [1..inf]. Default: <i>1</i>.</dd> 
<dt><b>-lm</b>, <b>--low-memory</b></dt> 
<dd>Decrease memory usage at the expense of runtime.</dd>
</dl> <h3>Verification Options:</h3>
<dl> 
<dt><b>-mN</b>, <b>--match-N</b></dt> 
<dd>N matches all other characters. Default: N matches nothing.</dd> 
<dt><b>-ed</b>, <b>--error-distr</b> <i>STRING</i></dt> 
<dd>Write error distribution to <i>FILE</i>.</dd> 
<dt><b>-mcl</b>, <b>--min-clipped-len</b> <i>INTEGER</i></dt> 
<dd>Set minimal read length for read clipping. In range [0..inf]. Default: <i>0</i>.</dd> 
<dt><b>-qih</b>, <b>--quality-in-header</b></dt> 
<dd>Quality string in fasta header.</dd>
</dl> <h2>FORMATS, NAMING, SORTING, AND COORDINATE SCHEMES</h2>
<p>RazerS supports various output formats. The output format is detected automatically from the file name suffix.</p>
<dl> 
<dt>.razers</dt> 
<dd>Razer format</dd> 
<dt>.fa, .fasta</dt> 
<dd>Enhanced Fasta format</dd> 
<dt>.eland</dt> 
<dd>Eland format</dd> 
<dt>.gff</dt> 
<dd>GFF format   <p>By default, reads and contigs are referred by their Fasta ids given in the input files. With the <b>-gn</b> and <b>-rn</b> options this behaviour can be changed:</p> </dd> 
<dt>0</dt> 
<dd>Use Fasta id.</dd> 
<dt>1</dt> 
<dd>Enumerate beginning with 1.</dd> 
<dt>2</dt> 
<dd>Use the read sequence (only for short reads!).   <p>The way matches are sorted in the output file can be changed with the <b>-so</b> option for the following formats: <b>razer</b>, <b>fasta</b>, <b>sam</b>, and <b>amos</b>. Primary and secondary sort keys are:</p> </dd> 
<dt>0</dt> 
<dd>1. read number, 2. genome position</dd> 
<dt>1</dt> 
<dd>1. genome position, 2. read number   <p>The coordinate space used for begin and end positions can be changed with the <b>-pf</b> option for the <b>razer</b> and <b>fasta</b> formats:</p> </dd> 
<dt>0</dt> 
<dd>Gap space. Gaps between characters are counted from 0.</dd> 
<dt>1</dt> 
<dd>Position space. Characters are counted from 1.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
<dt><b>razers</b> <b>example/genome.fa</b> <b>example/reads.fa</b> <b>-id</b> <b>-a</b> <b>-mN</b> <b>-v</b></dt> 
<dd>Map single-end reads with 4% error rate, indels, and output the alignments. Ns are considered to match everything.</dd> 
<dt><b>razers</b> <b>example/genome.fa</b> <b>example/reads.fa</b> <b>example/reads2.fa</b> <b>-id</b> <b>-mN</b></dt> 
<dd>Map paired-end reads with up to 4% errors, indels, and output concordantly mapped pairs within default library size. Ns are considered to match everything.</dd>
</dl>
