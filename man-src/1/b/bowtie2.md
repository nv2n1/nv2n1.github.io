---
title: "bowtie2(1)"
name: "bowtie2"
section: "1"
letter: "b"
url: "/docs/linux/man/1-bowtie2/"
description: "bowtie2 – wrapper for bowtie2-align-*"
---

<p>bowtie2 – wrapper for bowtie2-align-*</p> <h2>DESCRIPTION</h2>
<p>Bowtie 2 version 2.5.5 by Ben Langmead (langmea@cs.jhu.edu, www.cs.jhu.edu/~langmea)</p> <h2>USAGE</h2>
<p>bowtie2 [options]* <b>-x</b> &lt;bt2-idx&gt; {-1 &lt;m1&gt; <b>-2</b> &lt;m2&gt; | <b>-U</b> &lt;r&gt; | <b>--interleaved</b> &lt;i&gt; | <b>-b</b> &lt;bam&gt;} [-S &lt;sam&gt;]</p>
<dl> 
<dt>&lt;bt2-idx&gt;</dt> 
<dd>Index filename prefix (minus trailing .X.bt2). NOTE: Bowtie 1 and Bowtie 2 indexes are not compatible.</dd> 
<dt>&lt;m1&gt;</dt> 
<dd>Files with #1 mates, paired with files in &lt;m2&gt;. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;m2&gt;</dt> 
<dd>Files with #2 mates, paired with files in &lt;m1&gt;. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;r&gt;</dt> 
<dd>Files with unpaired reads. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;i&gt;</dt> 
<dd>Files with interleaved paired-end FASTQ/FASTA reads Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;bam&gt;</dt> 
<dd>Files are unaligned BAM sorted by read name.</dd> 
<dt>&lt;sam&gt;</dt> 
<dd>File for SAM output (default: stdout)</dd>
<dd>&lt;m1&gt;, &lt;m2&gt;, &lt;r&gt; can be comma-separated lists (no whitespace) and can be specified many times. E.g. '-U file1.fq,file2.fq <b>-U</b> file3.fq'.</dd></dl> <h2>OPTIONS (defaults in parentheses)</h2> <h3>Input:</h3>
<dl> 
<dt><b>-q</b></dt> 
<dd>query input files are FASTQ .fq/.fastq (default)</dd> 
<dt><b>--tab5</b></dt> 
<dd>query input files are TAB5 .tab5</dd> 
<dt><b>--tab6</b></dt> 
<dd>query input files are TAB6 .tab6</dd> 
<dt><b>--qseq</b></dt> 
<dd>query input files are in Illumina's qseq format</dd> 
<dt><b>-f</b></dt> 
<dd>query input files are (multi-)FASTA .fa/.mfa</dd> 
<dt><b>-r</b></dt> 
<dd>query input files are raw one-sequence-per-line</dd> 
<dt><b>-F</b> k:&lt;int&gt;,i:&lt;int&gt; query input files are continuous FASTA where reads</dt> 
<dd>are substrings (k-mers) extracted from the FASTA file and aligned at offsets 1, 1+i, 1+2i ... end of reference</dd> 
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
<dt><b>--trim-to</b> [3:|5:]&lt;int&gt; trim reads exceeding &lt;int&gt; bases from either 3' or 5' end</dt> 
<dd>If the read end is not specified then it defaults to 3 (0)</dd> 
<dt><b>--phred33</b></dt> 
<dd>qualities are Phred+33 (default)</dd> 
<dt><b>--phred64</b></dt> 
<dd>qualities are Phred+64</dd> 
<dt><b>--int-quals</b></dt> 
<dd>qualities encoded as space-delimited integers</dd>
</dl> <h3>Presets:</h3>
<p>Same as:</p>
<dl> 
 
<dd>For <b>--end-to-end</b>:</dd>
</dl>
<p><b>--very-fast</b> <b>-D</b> 5 <b>-R</b> 1 <b>-N</b> 0 <b>-L</b> 22 <b>-i</b> S,0,2.50</p>
<p><b>--fast</b> <b>-D</b> 10 <b>-R</b> 2 <b>-N</b> 0 <b>-L</b> 22 <b>-i</b> S,0,2.50</p>
<p><b>--sensitive</b> <b>-D</b> 15 <b>-R</b> 2 <b>-N</b> 0 <b>-L</b> 22 <b>-i</b> S,1,1.15 (default)</p>
<p><b>--very-sensitive</b> <b>-D</b> 20 <b>-R</b> 3 <b>-N</b> 0 <b>-L</b> 20 <b>-i</b> S,1,0.50</p>
<dl> 
 
<dd>For <b>--local</b>:</dd>
</dl>
<p><b>--very-fast-local</b> <b>-D</b> 5 <b>-R</b> 1 <b>-N</b> 0 <b>-L</b> 25 <b>-i</b> S,1,2.00</p>
<p><b>--fast-local</b> <b>-D</b> 10 <b>-R</b> 2 <b>-N</b> 0 <b>-L</b> 22 <b>-i</b> S,1,1.75</p>
<p><b>--sensitive-local</b> <b>-D</b> 15 <b>-R</b> 2 <b>-N</b> 0 <b>-L</b> 20 <b>-i</b> S,1,0.75 (default)</p>
<p><b>--very-sensitive-local</b> <b>-D</b> 20 <b>-R</b> 3 <b>-N</b> 0 <b>-L</b> 20 <b>-i</b> S,1,0.50</p> <h3>Alignment:</h3>
<dl> 
<dt><b>-N</b> &lt;int&gt;</dt> 
<dd>max # mismatches in seed alignment; can be 0 or 1 (0)</dd> 
<dt><b>-L</b> &lt;int&gt;</dt> 
<dd>length of seed substrings; must be &gt;3, &lt;32 (22)</dd> 
<dt><b>-i</b> &lt;func&gt;</dt> 
<dd>interval between seed substrings w/r/t read len (S,1,1.15)</dd> 
<dt><b>--n-ceil</b> &lt;func&gt;</dt> 
<dd>func for max # non-A/C/G/Ts permitted in aln (L,0,0.15)</dd> 
<dt><b>--dpad</b> &lt;int&gt;</dt> 
<dd>include &lt;int&gt; extra ref chars on sides of DP table (15)</dd> 
<dt><b>--gbar</b> &lt;int&gt;</dt> 
<dd>disallow gaps within &lt;int&gt; nucs of read extremes (4)</dd> 
<dt><b>--ignore-quals</b></dt> 
<dd>treat all quality values as 30 on Phred scale (off)</dd> 
<dt><b>--nofw</b></dt> 
<dd>do not align forward (original) version of read (off)</dd> 
<dt><b>--norc</b></dt> 
<dd>do not align reverse-complement version of read (off)</dd> 
<dt><b>--no-1mm-upfront</b></dt> 
<dd>do not allow 1 mismatch alignments before attempting to scan for the optimal seeded alignments</dd> 
<dt><b>--end-to-end</b></dt> 
<dd>entire read must align; no clipping (on)</dd>
<dd>OR</dd></dl>
<dl> 
<dt><b>--local</b></dt> 
<dd>local alignment; ends might be soft clipped (off)</dd>
</dl> <h3>Scoring:</h3>
<dl> 
<dt><b>--ma</b> &lt;int&gt;</dt> 
<dd>match bonus (0 for <b>--end-to-end</b>, 2 for <b>--local</b>)</dd> 
<dt><b>--mp</b> &lt;int&gt;</dt> 
<dd>max penalty for mismatch; lower qual = lower penalty (6)</dd> 
<dt><b>--np</b> &lt;int&gt;</dt> 
<dd>penalty for non-A/C/G/Ts in read/ref (1)</dd> 
<dt><b>--rdg</b> &lt;int&gt;,&lt;int&gt;</dt> 
<dd>read gap open, extend penalties (5,3)</dd> 
<dt><b>--rfg</b> &lt;int&gt;,&lt;int&gt;</dt> 
<dd>reference gap open, extend penalties (5,3)</dd> 
<dt><b>--score-min</b> &lt;func&gt; min acceptable alignment score w/r/t read length</dt> 
<dd>(G,20,8 for local, L,-0.6,-0.6 for end-to-end)</dd>
</dl> <h3>Reporting:</h3>
<dl> 
<dt>(default)</dt> 
<dd>look for multiple alignments, report best, with MAPQ</dd>
<dd>OR</dd></dl>
<dl> 
<dt><b>-k</b> &lt;int&gt;</dt> 
<dd>report up to &lt;int&gt; alns per read; MAPQ not meaningful</dd>
<dd>OR</dd></dl>
<dl> 
<dt><b>-a</b>/--all</dt> 
<dd>report all alignments; very slow without <b>-l</b>, MAPQ not meaningful</dd>
</dl> <h3>Effort:</h3>
<dl> 
<dt><b>-l</b>/--lowseeds &lt;n&gt;</dt> 
<dd>ignore any low quality seeds with ranges over threshold (0=no cut, if percentage, mili or nano, relative to idx size)</dd> 
<dt><b>-D</b> &lt;int&gt;</dt> 
<dd>give up extending after &lt;int&gt; failed extends in a row (15)</dd> 
<dt><b>-R</b> &lt;int&gt;</dt> 
<dd>for reads w/ repetitive seeds, try &lt;int&gt; sets of seeds (2)</dd> 
<dt><b>-d</b>/--deterministic-seeds</dt> 
<dd>Consider all seeds in order (no subsampling, best with <b>-a</b>)</dd>
<dd>Paired-end:</dd></dl>
<dl> 
<dt><b>-I</b>/--minins &lt;int&gt;</dt> 
<dd>minimum fragment length (0)</dd> 
<dt><b>-X</b>/--maxins &lt;int&gt;</dt> 
<dd>maximum fragment length (500)</dd>
</dl>
<p><b>--fr</b>/--rf/--ff <b>-1</b>, <b>-2</b> mates align fw/rev, rev/fw, fw/fw (<b>--fr</b>)</p>
<dl> 
<dt><b>--no-mixed</b></dt> 
<dd>suppress unpaired alignments for paired reads</dd> 
<dt><b>--no-discordant</b></dt> 
<dd>suppress discordant alignments for paired reads</dd> 
<dt><b>--dovetail</b></dt> 
<dd>concordant when mates extend past each other</dd> 
<dt><b>--no-contain</b></dt> 
<dd>not concordant when one mate alignment contains other</dd> 
<dt><b>--no-overlap</b></dt> 
<dd>not concordant when mates overlap at all</dd>
<dd>BAM:</dd></dl>
<dl> 
<dt><b>--align-paired-reads</b></dt> 
<dd>Bowtie2 will, by default, attempt to align unpaired BAM reads. Use this option to align paired-end reads instead.</dd> 
<dt><b>--preserve-tags</b></dt> 
<dd>Preserve tags from the original BAM record by appending them to the end of the corresponding SAM output.</dd>
</dl> <h3>Output:</h3>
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
<dd>(Note: for <b>--un</b>, <b>--al</b>, <b>--un-conc</b>, or <b>--al-conc</b>, add '-gz' to the option name, e.g. <b>--un-gz</b> &lt;path&gt;, to gzip compress output, or add '-bz2' to bzip2 compress output.)</dd></dl>
<dl> 
<dt><b>--quiet</b></dt> 
<dd>print nothing to stderr except serious errors</dd> 
<dt><b>--met-file</b> &lt;path&gt;</dt> 
<dd>send metrics to file at &lt;path&gt; (off)</dd> 
<dt><b>--met-stderr</b></dt> 
<dd>send metrics to stderr (off)</dd> 
<dt><b>--met</b> &lt;int&gt;</dt> 
<dd>report internal counters &amp; metrics every &lt;int&gt; secs (1)</dd> 
<dt><b>--no-unal</b></dt> 
<dd>suppress SAM records for unaligned reads</dd> 
<dt><b>--no-head</b></dt> 
<dd>suppress header lines, i.e. lines starting with @</dd> 
<dt><b>--no-sq</b></dt> 
<dd>suppress @SQ header lines</dd> 
<dt><b>--rg-id</b> &lt;text&gt;</dt> 
<dd>set read group id, reflected in @RG line and RG:Z: opt field</dd> 
<dt><b>--rg</b> &lt;text&gt;</dt> 
<dd>add &lt;text&gt; (&quot;lab:value&quot;) to @RG line of SAM header. Note: @RG line only printed when <b>--rg-id</b> is set.</dd> 
<dt><b>--omit-sec-seq</b></dt> 
<dd>put '*' in SEQ and QUAL fields for secondary alignments.</dd> 
<dt><b>--sam-no-qname-trunc</b></dt> 
<dd>Suppress standard behavior of truncating readname at first whitespace at the expense of generating non-standard SAM.</dd> 
<dt><b>--xeq</b></dt> 
<dd>Use '='/'X', instead of 'M,' to specify matches/mismatches in SAM record.</dd> 
<dt><b>--soft-clipped-unmapped-tlen</b></dt> 
<dd>Exclude soft-clipped bases when reporting TLEN.</dd> 
<dt><b>--sam-append-comment</b></dt> 
<dd>Append FASTA/FASTQ comment to SAM record.</dd> 
<dt><b>--sam-opt-config</b> &lt;config&gt;</dt> 
<dd>Use &lt;config&gt;, example '-MD,YP,-AS', to toggle SAM Optional fields.</dd>
</dl> <h3>Performance:</h3>
<p><b>-p</b>/--threads &lt;int&gt; number of alignment threads to launch (1)</p>
<dl> 
<dt><b>--reorder</b></dt> 
<dd>force SAM output order to match order of input reads</dd> 
<dt><b>--mm</b></dt> 
<dd>use memory-mapped I/O for index; many 'bowtie's can share</dd>
</dl> <h3>Other:</h3>
<dl> 
<dt><b>--qc-filter</b></dt> 
<dd>filter out reads that are bad according to QSEQ filter</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator (0)</dd> 
<dt><b>--non-deterministic</b></dt> 
<dd>seed rand. gen. arbitrarily instead of using read attributes</dd> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print this usage message</dd>
</dl>
