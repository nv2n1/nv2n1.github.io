---
title: "hisat2(1)"
name: "hisat2"
section: "1"
letter: "h"
url: "/docs/linux/man/1-hisat2/"
description: "hisat2-align-s – graph-based alignment of short nucleotide reads to many genomes, wrapper script"
---

<p>hisat2-align-s – graph-based alignment of short nucleotide reads to many genomes, wrapper script</p> <h2>DESCRIPTION</h2>
<p>HISAT2 version 2.2.1 by Daehwan Kim (infphilo@gmail.com, www.ccb.jhu.edu/people/infphilo) Usage:</p>
<dl> 
 
<dd>hisat2 [options]* <b>-x</b> &lt;ht2-idx&gt; {-1 &lt;m1&gt; <b>-2</b> &lt;m2&gt; | <b>-U</b> &lt;r&gt;} [-S &lt;sam&gt;]</dd>
</dl>
<dl> 
<dt>&lt;ht2-idx&gt;</dt> 
<dd>Index filename prefix (minus trailing .X.ht2).</dd> 
<dt>&lt;m1&gt;</dt> 
<dd>Files with #1 mates, paired with files in &lt;m2&gt;. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;m2&gt;</dt> 
<dd>Files with #2 mates, paired with files in &lt;m1&gt;. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;r&gt;</dt> 
<dd>Files with unpaired reads. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;sam&gt;</dt> 
<dd>File for SAM output (default: stdout)</dd>
<dd>&lt;m1&gt;, &lt;m2&gt;, &lt;r&gt; can be comma-separated lists (no whitespace) and can be specified many times. E.g. '-U file1.fq,file2.fq <b>-U</b> file3.fq'.</dd></dl>
<p>Options (defaults in parentheses):</p>
<dl> 
 
<dd>Input:</dd>
</dl>
<dl> 
<dt><b>-q</b></dt> 
<dd>query input files are FASTQ .fq/.fastq (default)</dd> 
<dt><b>--qseq</b></dt> 
<dd>query input files are in Illumina's qseq format</dd> 
<dt><b>-f</b></dt> 
<dd>query input files are (multi-)FASTA .fa/.mfa</dd> 
<dt><b>-r</b></dt> 
<dd>query input files are raw one-sequence-per-line</dd> 
<dt><b>-c</b></dt> 
<dd>&lt;m1&gt;, &lt;m2&gt;, &lt;r&gt; are sequences themselves, not files</dd> 
<dt><b>-s</b>/--skip &lt;int&gt;</dt> 
<dd>skip the first &lt;int&gt; reads/pairs in the input (none)</dd> 
<dt><b>-u</b>/--upto &lt;int&gt;</dt> 
<dd>stop after first &lt;int&gt; reads/pairs (no limit)</dd> 
<dt><b>-5</b>/--trim5 &lt;int&gt;</dt> 
<dd>trim &lt;int&gt; bases from 5'/left end of reads (0)</dd> 
<dt><b>-3</b>/--trim3 &lt;int&gt;</dt> 
<dd>trim &lt;int&gt; bases from 3'/right end of reads (0)</dd> 
<dt><b>--phred33</b></dt> 
<dd>qualities are Phred+33 (default)</dd> 
<dt><b>--phred64</b></dt> 
<dd>qualities are Phred+64</dd> 
<dt><b>--int-quals</b></dt> 
<dd>qualities encoded as space-delimited integers</dd> 
<dt>Presets:</dt> 
<dd>Same as:</dd>
</dl>
<p><b>--fast</b> <b>--no-repeat-index</b></p>
<p><b>--sensitive</b> <b>--bowtie2-dp</b> 1 <b>-k</b> 30 <b>--score-min</b> L,0,-0.5</p>
<p><b>--very-sensitive</b> <b>--bowtie2-dp</b> 2 <b>-k</b> 50 <b>--score-min</b> L,0,-1</p>
<dl> 
 
<dd>Alignment:</dd>
</dl>
<p><b>--bowtie2-dp</b> &lt;int&gt; use Bowtie2's dynamic programming alignment algorithm (0) - 0: no dynamic programming, 1: conditional dynamic programming, and 2: unconditional dynamic programming (slowest)</p>
<dl> 
<dt><b>--n-ceil</b> &lt;func&gt;</dt> 
<dd>func for max # non-A/C/G/Ts permitted in aln (L,0,0.15)</dd> 
<dt><b>--ignore-quals</b></dt> 
<dd>treat all quality values as 30 on Phred scale (off)</dd> 
<dt><b>--nofw</b></dt> 
<dd>do not align forward (original) version of read (off)</dd> 
<dt><b>--norc</b></dt> 
<dd>do not align reverse-complement version of read (off)</dd> 
<dt><b>--no-repeat-index</b></dt> 
<dd>do not use repeat index</dd>
<dd>Spliced Alignment:</dd></dl>
<dl> 
<dt><b>--pen-cansplice</b> &lt;int&gt;</dt> 
<dd>penalty for a canonical splice site (0)</dd> 
<dt><b>--pen-noncansplice</b> &lt;int&gt;</dt> 
<dd>penalty for a non-canonical splice site (12)</dd> 
<dt><b>--pen-canintronlen</b> &lt;func&gt;</dt> 
<dd>penalty for long introns (G,-8,1) with canonical splice sites</dd> 
<dt><b>--pen-noncanintronlen</b> &lt;func&gt;</dt> 
<dd>penalty for long introns (G,-8,1) with noncanonical splice sites</dd> 
<dt><b>--min-intronlen</b> &lt;int&gt;</dt> 
<dd>minimum intron length (20)</dd> 
<dt><b>--max-intronlen</b> &lt;int&gt;</dt> 
<dd>maximum intron length (500000)</dd> 
<dt><b>--known-splicesite-infile</b> &lt;path&gt;</dt> 
<dd>provide a list of known splice sites</dd> 
<dt><b>--novel-splicesite-outfile</b> &lt;path&gt;</dt> 
<dd>report a list of splice sites</dd> 
<dt><b>--novel-splicesite-infile</b> &lt;path&gt;</dt> 
<dd>provide a list of novel splice sites</dd> 
<dt><b>--no-temp-splicesite</b></dt> 
<dd>disable the use of splice sites found</dd> 
<dt><b>--no-spliced-alignment</b></dt> 
<dd>disable spliced alignment</dd> 
<dt><b>--rna-strandness</b> &lt;string&gt;</dt> 
<dd>specify strand-specific information (unstranded)</dd> 
<dt><b>--tmo</b></dt> 
<dd>reports only those alignments within known transcriptome</dd> 
<dt><b>--dta</b></dt> 
<dd>reports alignments tailored for transcript assemblers</dd> 
<dt><b>--dta-cufflinks</b></dt> 
<dd>reports alignments tailored specifically for cufflinks</dd> 
<dt><b>--avoid-pseudogene</b></dt> 
<dd>tries to avoid aligning reads to pseudogenes (experimental option)</dd> 
<dt><b>--no-templatelen-adjustment</b></dt> 
<dd>disables template length adjustment for RNA-seq reads</dd>
<dd>Scoring:</dd></dl>
<dl> 
<dt><b>--mp</b> &lt;int&gt;,&lt;int&gt;</dt> 
<dd>max and min penalties for mismatch; lower qual = lower penalty &lt;6,2&gt;</dd> 
<dt><b>--sp</b> &lt;int&gt;,&lt;int&gt;</dt> 
<dd>max and min penalties for soft-clipping; lower qual = lower penalty &lt;2,1&gt;</dd> 
<dt><b>--no-softclip</b></dt> 
<dd>no soft-clipping</dd> 
<dt><b>--np</b> &lt;int&gt;</dt> 
<dd>penalty for non-A/C/G/Ts in read/ref (1)</dd> 
<dt><b>--rdg</b> &lt;int&gt;,&lt;int&gt;</dt> 
<dd>read gap open, extend penalties (5,3)</dd> 
<dt><b>--rfg</b> &lt;int&gt;,&lt;int&gt;</dt> 
<dd>reference gap open, extend penalties (5,3)</dd> 
<dt><b>--score-min</b> &lt;func&gt; min acceptable alignment score w/r/t read length</dt> 
<dd>(L,0.0,-0.2)</dd>
<dd>Reporting:</dd></dl>
<dl> 
<dt><b>-k</b> &lt;int&gt;</dt> 
<dd>It searches for at most &lt;int&gt; distinct, primary alignments for each read. Primary alignments mean alignments whose alignment score is equal to or higher than any other alignments. The search terminates when it cannot find more distinct valid alignments, or when it finds &lt;int&gt;, whichever happens first. The alignment score for a paired-end alignment equals the sum of the alignment scores of the individual mates. Each reported read or pair alignment beyond the first has the SAM ???secondary??? bit (which equals 256) set in its FLAGS field. For reads that have more than &lt;int&gt; distinct, valid alignments, hisat2 does not guarantee that the &lt;int&gt; alignments reported are the best possible in terms of alignment score. Default: 5 (linear index) or 10 (graph index). Note: HISAT2 is not designed with large values for <b>-k</b> in mind, and when aligning reads to long, repetitive genomes, large <b>-k</b> could make alignment much slower.</dd> 
<dt><b>--max-seeds</b> &lt;int&gt;</dt> 
<dd>HISAT2, like other aligners, uses seed-and-extend approaches. HISAT2 tries to extend seeds to full-length alignments. In HISAT2, <b>--max-seeds</b> is used to control the maximum number of seeds that will be extended. For DNA-read alignment (<b>--no-spliced-alignment</b>), HISAT2 extends up to these many seeds and skips the rest of the seeds. For RNA-read alignment, HISAT2 skips extending seeds and reports no alignments if the number of seeds is larger than the number specified with the option, to be compatible with previous versions of HISAT2. Large values for <b>--max-seeds</b> may improve alignment sensitivity, but HISAT2 is not designed with large values for <b>--max-seeds</b> in mind, and when aligning reads to long, repetitive genomes, large <b>--max-seeds</b> could make alignment much slower. The default value is the maximum of 5 and the value that comes with <b>-k</b> times 2.</dd> 
<dt><b>-a</b>/--all</dt> 
<dd>HISAT2 reports all alignments it can find. Using the option is equivalent to using both <b>--max-seeds</b> and <b>-k</b> with the maximum value that a 64-bit signed integer can represent (9,223,372,036,854,775,807).</dd> 
<dt><b>--repeat</b></dt> 
<dd>report alignments to repeat sequences directly</dd>
<dd>Paired-end:</dd></dl>
<dl> 
<dt><b>-I</b>/--minins &lt;int&gt;</dt> 
<dd>minimum fragment length (0), only valid with <b>--no-spliced-alignment</b></dd> 
<dt><b>-X</b>/--maxins &lt;int&gt;</dt> 
<dd>maximum fragment length (500), only valid with <b>--no-spliced-alignment</b></dd>
</dl>
<p><b>--fr</b>/--rf/--ff <b>-1</b>, <b>-2</b> mates align fw/rev, rev/fw, fw/fw (<b>--fr</b>)</p>
<dl> 
<dt><b>--no-mixed</b></dt> 
<dd>suppress unpaired alignments for paired reads</dd> 
<dt><b>--no-discordant</b></dt> 
<dd>suppress discordant alignments for paired reads</dd>
<dd>Output:</dd></dl>
<dl> 
<dt><b>-t</b>/--time</dt> 
<dd>print wall-clock time taken by search phases</dd> 
<dt><b>--un</b> &lt;path&gt;</dt> 
<dd>write unpaired reads that didn't align to &lt;path&gt;</dd> 
<dt><b>--al</b> &lt;path&gt;</dt> 
<dd>write unpaired reads that aligned at least once to &lt;path&gt;</dd> 
<dt><b>--un-conc</b> &lt;path&gt;</dt> 
<dd>write pairs that didn't align concordantly to &lt;path&gt;</dd> 
<dt><b>--al-conc</b> &lt;path&gt;</dt> 
<dd>write pairs that aligned concordantly at least once to &lt;path&gt;</dd>
<dd>(Note: for <b>--un</b>, <b>--al</b>, <b>--un-conc</b>, or <b>--al-conc</b>, add '-gz' to the option name, e.g. <b>--un-gz</b> &lt;path&gt;, to gzip compress output, or add '-bz2' to bzip2 compress output.) <b>--summary-file</b> &lt;path&gt; print alignment summary to this file. <b>--new-summary</b> print alignment summary in a new style, which is more machine-friendly. <b>--quiet</b> print nothing to stderr except serious errors <b>--met-file</b> &lt;path&gt; send metrics to file at &lt;path&gt; (off) <b>--met-stderr</b> send metrics to stderr (off) <b>--met</b> &lt;int&gt; report internal counters &amp; metrics every &lt;int&gt; secs (1) <b>--no-head</b> suppress header lines, i.e. lines starting with @ <b>--no-sq</b> suppress @SQ header lines <b>--rg-id</b> &lt;text&gt; set read group id, reflected in @RG line and RG:Z: opt field <b>--rg</b> &lt;text&gt; add &lt;text&gt; (&quot;lab:value&quot;) to @RG line of SAM header.</dd> 
 
<dd>Note: @RG line only printed when <b>--rg-id</b> is set.</dd></dl>
<dl> 
<dt><b>--omit-sec-seq</b></dt> 
<dd>put '*' in SEQ and QUAL fields for secondary alignments.</dd>
<dd>Performance:</dd></dl>
<p><b>-o</b>/--offrate &lt;int&gt; override offrate of index; must be &gt;= index's offrate</p>
<p><b>-p</b>/--threads &lt;int&gt; number of alignment threads to launch (1)</p>
<dl> 
<dt><b>--reorder</b></dt> 
<dd>force SAM output order to match order of input reads</dd> 
<dt><b>--mm</b></dt> 
<dd>use memory-mapped I/O for index; many 'hisat2's can share</dd>
<dd>Other:</dd></dl>
<dl> 
<dt><b>--qc-filter</b></dt> 
<dd>filter out reads that are bad according to QSEQ filter</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator (0)</dd>
</dl>
<p><b>--non-deterministic</b> seed rand. gen. arbitrarily instead of using read attributes</p>
<dl> 
<dt><b>--remove-chrname</b></dt> 
<dd>remove 'chr' from reference names in alignment</dd> 
<dt><b>--add-chrname</b></dt> 
<dd>add 'chr' to reference names in alignment</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print this usage message</dd>
</dl>
<p>64-bit Built on Debian 21 January 2026 Compiler: gcc version 15.2.0 (Ubuntu 15.2.0-11ubuntu1) Options: <b>-O3</b> <b>-funroll-loops</b> <b>-g3</b> <b>-Wdate-time</b> <b>-D_FORTIFY_SOURCE</b>=<i>3</i> <b>-std</b>=<i>c</i>++11 Sizeof {int, long, long long, void*, size_t, off_t}: {4, 8, 8, 8, 8, 8}</p>
