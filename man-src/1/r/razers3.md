---
title: "razers3(1)"
name: "razers3"
section: "1"
letter: "r"
url: "/docs/linux/man/1-razers3/"
description: "razers3 – Faster, fully sensitive read mapping"
---

<p>razers3 – Faster, fully sensitive read mapping</p> <h2>SYNOPSIS</h2>
<pre><code>razers3 [OPTIONS] &lt;GENOME FILE&gt; &lt;READS FILE&gt;
razers3 [OPTIONS] &lt;GENOME FILE&gt; &lt;PE-READS FILE1&gt; &lt;PE-READS FILE2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>RazerS 3 is a versatile full-sensitive read mapper based on k-mer counting and seeding filters. It supports single and paired-end mapping, shared-memory parallelism, and optimally parametrizes the filter based on a user-defined minimal sensitivity. See <i>https://www.seqan.de/apps/razers3</i> for more information.</p>
<p>Input to RazerS 3 is a reference genome file and either one file with single-end reads or two files containing left or right mates of paired-end reads. Use - to read single-end reads from stdin.</p>
<p>(c) Copyright 2009-2026 by David Weese.</p> <h2>REQUIRED ARGUMENTS</h2>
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
<dt><b>-i</b>, <b>--percent-identity</b> <i>DOUBLE</i></dt> 
<dd>Percent identity threshold. In range [50..100]. Default: <i>95</i>.</dd> 
<dt><b>-rr</b>, <b>--recognition-rate</b> <i>DOUBLE</i></dt> 
<dd>Percent recognition rate. In range [80..100]. Default: <i>100</i>.</dd> 
<dt><b>-ng</b>, <b>--no-gaps</b></dt> 
<dd>Allow only mismatches, no indels. Default: allow both.</dd> 
<dt><b>-f</b>, <b>--forward</b></dt> 
<dd>Map reads only to forward strands.</dd> 
<dt><b>-r</b>, <b>--reverse</b></dt> 
<dd>Map reads only to reverse strands.</dd> 
<dt><b>-m</b>, <b>--max-hits</b> <i>INTEGER</i></dt> 
<dd>Output only &lt;<i>NUM</i>&gt; of the best hits. In range [1..inf]. Default: <i>100</i>.</dd> 
<dt><b>--unique</b></dt> 
<dd>Output only unique best matches (-m 1 -dr 0 -pa).</dd> 
<dt><b>-tr</b>, <b>--trim-reads</b> <i>INTEGER</i></dt> 
<dd>Trim reads to given length. Default: off. In range [14..inf].</dd> 
<dt><b>-o</b>, <b>--output</b> <i>OUTPUT_FILE</i></dt> 
<dd>Mapping result filename (use - to dump to stdout in razers format). Default: &lt;<i>READS FILE</i>&gt;.razers. Valid filetypes are: <i>.sam</i>, <i>.razers</i>, <i>.gff</i>, <i>.fasta</i>, <i>.fa</i>, <i>.eland</i>, <i>.bam</i>, and <i>.afg</i>.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Verbose mode.</dd> 
<dt><b>-vv</b>, <b>--vverbose</b></dt> 
<dd>Very verbose mode.</dd>
</dl> <h3>Paired-end Options:</h3>
<dl> 
<dt><b>-ll</b>, <b>--library-length</b> <i>INTEGER</i></dt> 
<dd>Paired-end library length. In range [1..inf]. Default: <i>220</i>.</dd> 
<dt><b>-le</b>, <b>--library-error</b> <i>INTEGER</i></dt> 
<dd>Paired-end library length tolerance. In range [0..inf]. Default: <i>50</i>.</dd>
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
<dd>Select how reads are named (see Naming section below). In range [0..3]. Default: <i>0</i>.</dd> 
<dt><b>--full-readid</b></dt> 
<dd>Use the whole read id (don't clip after whitespace).</dd> 
<dt><b>-so</b>, <b>--sort-order</b> <i>INTEGER</i></dt> 
<dd>Select how matches are sorted (see Sorting section below). In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-pf</b>, <b>--position-format</b> <i>INTEGER</i></dt> 
<dd>Select begin/end position numbering (see Coordinate section below). In range [0..1]. Default: <i>0</i>.</dd> 
<dt><b>-ds</b>, <b>--dont-shrink-alignments</b></dt> 
<dd>Disable alignment shrinking in SAM. This is required for generating a gold mapping for Rabema.</dd>
</dl> <h3>Filtration Options:</h3>
<dl> 
<dt><b>-fl</b>, <b>--filter</b> <i>STRING</i></dt> 
<dd>Select k-mer filter. One of <i>pigeonhole</i> and <i>swift</i>. Default: <i>pigeonhole</i>.</dd> 
<dt><b>-mr</b>, <b>--mutation-rate</b> <i>DOUBLE</i></dt> 
<dd>Set the percent mutation rate (<i>pigeonhole</i>). In range [0..20]. Default: <i>5</i>.</dd> 
<dt><b>-ol</b>, <b>--overlap-length</b> <i>INTEGER</i></dt> 
<dd>Manually set the overlap length of adjacent k-mers (<i>pigeonhole</i>). In range [0..inf].</dd> 
<dt><b>-pd</b>, <b>--param-dir</b> <i>STRING</i></dt> 
<dd>Read user-computed parameter files in the directory &lt;<i>DIR</i>&gt; (<i>swift</i>).</dd> 
<dt><b>-t</b>, <b>--threshold</b> <i>INTEGER</i></dt> 
<dd>Manually set minimum k-mer count threshold (<i>swift</i>). In range [1..inf].</dd> 
<dt><b>-tl</b>, <b>--taboo-length</b> <i>INTEGER</i></dt> 
<dd>Set taboo length (<i>swift</i>). In range [1..inf]. Default: <i>1</i>.</dd> 
<dt><b>-s</b>, <b>--shape</b> <i>STRING</i></dt> 
<dd>Manually set k-mer shape.</dd> 
<dt><b>-oc</b>, <b>--overabundance-cut</b> <i>INTEGER</i></dt> 
<dd>Set k-mer overabundance cut ratio. In range [0..1]. Default: <i>1</i>.</dd> 
<dt><b>-rl</b>, <b>--repeat-length</b> <i>INTEGER</i></dt> 
<dd>Skip simple-repeats of length &lt;<i>NUM</i>&gt;. In range [1..inf]. Default: <i>1000</i>.</dd> 
<dt><b>-lf</b>, <b>--load-factor</b> <i>DOUBLE</i></dt> 
<dd>Set the load factor for the open addressing k-mer index. In range [1..inf]. Default: <i>1.6</i>.</dd>
</dl> <h3>Verification Options:</h3>
<dl> 
<dt><b>-mN</b>, <b>--match-N</b></dt> 
<dd>N matches all other characters. Default: N matches nothing.</dd> 
<dt><b>-ed</b>, <b>--error-distr</b> <i>STRING</i></dt> 
<dd>Write error distribution to <i>FILE</i>.</dd> 
<dt><b>-mf</b>, <b>--mismatch-file</b> <i>STRING</i></dt> 
<dd>Write mismatch patterns to <i>FILE</i>.</dd>
</dl> <h3>Misc Options:</h3>
<dl> 
<dt><b>-cm</b>, <b>--compact-mult</b> <i>DOUBLE</i></dt> 
<dd>Multiply compaction threshold by this value after reaching and compacting. In range [0..inf]. Default: <i>2.2</i>.</dd> 
<dt><b>-ncf</b>, <b>--no-compact-frac</b> <i>DOUBLE</i></dt> 
<dd>Don't compact if in this last fraction of genome. In range [0..1]. Default: <i>0.05</i>.</dd>
</dl> <h3>Parallelism Options:</h3>
<dl> 
<dt><b>-tc</b>, <b>--thread-count</b> <i>INTEGER</i></dt> 
<dd>Set the number of threads to use (0 to force sequential mode). In range [0..inf]. Default: <i>1</i>.</dd> 
<dt><b>-pws</b>, <b>--parallel-window-size</b> <i>INTEGER</i></dt> 
<dd>Collect candidates in windows of this length. In range [1..inf]. Default: <i>500000</i>.</dd> 
<dt><b>-pvs</b>, <b>--parallel-verification-size</b> <i>INTEGER</i></dt> 
<dd>Verify candidates in packages of this size. In range [1..inf]. Default: <i>100</i>.</dd> 
<dt><b>-pvmpc</b>, <b>--parallel-verification-max-package-count</b> <i>INTEGER</i></dt> 
<dd>Largest number of packages to create for verification per thread-1. In range [1..inf]. Default: <i>100</i>.</dd> 
<dt><b>-amms</b>, <b>--available-matches-memory-size</b> <i>INTEGER</i></dt> 
<dd>Bytes of main memory available for storing matches. In range [-1..inf]. Default: <i>0</i>.</dd> 
<dt><b>-mhst</b>, <b>--match-histo-start-threshold</b> <i>INTEGER</i></dt> 
<dd>When to start histogram. In range [1..inf]. Default: <i>5</i>.</dd>
</dl> <h2>FORMATS, NAMING, SORTING, AND COORDINATE SCHEMES</h2>
<p>RazerS 3 supports various output formats. The output format is detected automatically from the file name suffix.</p>
<dl> 
<dt>.razers</dt> 
<dd>Razer format</dd> 
<dt>.fa, .fasta</dt> 
<dd>Enhanced Fasta format</dd> 
<dt>.eland</dt> 
<dd>Eland format</dd> 
<dt>.gff</dt> 
<dd>GFF format</dd> 
<dt>.sam</dt> 
<dd>SAM format</dd> 
<dt>.bam</dt> 
<dd>BAM format</dd> 
<dt>.afg</dt> 
<dd>Amos AFG format <p>By default, reads and contigs are referred by their Fasta ids given in the input files. With the <b>-gn</b> and <b>-rn</b> options this behaviour can be changed:</p> </dd> 
<dt>0</dt> 
<dd>Use Fasta id.</dd> 
<dt>1</dt> 
<dd>Enumerate beginning with 1.</dd> 
<dt>2</dt> 
<dd>Use the read sequence (only for short reads!).</dd> 
<dt>3</dt> 
<dd>Use the Fasta id, do NOT append /L or /R for mate pairs.   <p>The way matches are sorted in the output file can be changed with the <b>-so</b> option for the following formats: <b>razers</b>, <b>fasta</b>, <b>sam</b>, and <b>afg</b>. Primary and secondary sort keys are:</p> </dd> 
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
<dt><b>razers3</b> <b>-i</b> <b>96</b> <b>-tc</b> <b>12</b> <b>-o</b> <b>mapped.razers</b> <b>hg18.fa</b> <b>reads.fq</b></dt> 
<dd>Map single-end reads with 4% error rate using 12 threads.</dd> 
<dt><b>razers3</b> <b>-i</b> <b>95</b> <b>-no-gaps</b> <b>-o</b> <b>mapped.razers</b> <b>hg18.fa</b> <b>reads.fq.gz</b></dt> 
<dd>Map single-end gzipped reads with 5% error rate and no indels.</dd> 
<dt><b>razers3</b> <b>-i</b> <b>94</b> <b>-rr</b> <b>95</b> <b>-tc</b> <b>12</b> <b>-ll</b> <b>280</b> <b>--le</b> <b>80</b> <b>-o</b> <b>mapped.razers</b> <b>hg18.fa</b> <b>reads_1.fq</b> <b>reads_2.fq</b></dt> 
<dd>Map paired-end reads with up to 6% errors, 95% sensitivity, 12 threads, and only output aligned pairs with an outer distance of 200-360bp.</dd>
</dl>
