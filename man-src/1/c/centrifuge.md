---
title: "centrifuge(1)"
name: "centrifuge"
section: "1"
letter: "c"
url: "/docs/linux/man/1-centrifuge/"
description: "centrifuge – rapid and memory-efficient system for classification of DNA sequences"
---

<p>centrifuge – rapid and memory-efficient system for classification of DNA sequences</p> <h2>DESCRIPTION</h2>
<p>Centrifuge version 1.0.3-beta by the Centrifuge developer team (centrifuge.metagenomics@gmail.com) Usage:</p>
<dl> 
 
<dd>centrifuge [options]* <b>-x</b> &lt;cf-idx&gt; {-1 &lt;m1&gt; <b>-2</b> &lt;m2&gt; | <b>-U</b> &lt;r&gt;} [-S &lt;filename&gt;] [--report-file &lt;report&gt;]</dd>
</dl>
<dl> 
<dt>&lt;cf-idx&gt;</dt> 
<dd>Index filename prefix (minus trailing .X.cf).</dd> 
<dt>&lt;m1&gt;</dt> 
<dd>Files with #1 mates, paired with files in &lt;m2&gt;. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;m2&gt;</dt> 
<dd>Files with #2 mates, paired with files in &lt;m1&gt;. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;r&gt;</dt> 
<dd>Files with unpaired reads. Could be gzip'ed (extension: .gz) or bzip2'ed (extension: .bz2).</dd> 
<dt>&lt;filename&gt;</dt> 
<dd>File for classification output (default: stdout)</dd> 
<dt>&lt;report&gt;</dt> 
<dd>File for tabular report output (default: centrifuge_report.tsv)</dd>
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
<dt><b>--ignore-quals</b></dt> 
<dd>treat all quality values as 30 on Phred scale (off)</dd> 
<dt><b>--nofw</b></dt> 
<dd>do not align forward (original) version of read (off)</dd> 
<dt><b>--norc</b></dt> 
<dd>do not align reverse-complement version of read (off)</dd>
</dl> <h3>Classification:</h3>
<dl> 
<dt><b>--min-hitlen</b> &lt;int&gt;</dt> 
<dd>minimum length of partial hits (default 22, must be greater than 15)</dd> 
<dt><b>--min-totallen</b> &lt;int&gt;</dt> 
<dd>minimum summed length of partial hits per read (default 0)</dd>
</dl>
<p><b>--host-taxids</b> &lt;taxids&gt; comma-separated list of taxonomic IDs that will be preferred in classification</p>
<p><b>--exclude-taxids</b> &lt;taxids&gt; comma-separated list of taxonomic IDs that will be excluded in classification</p>
<dl> 
 
<dd>Output:</dd>
</dl>
<dl> 
<dt><b>--out-fmt</b> &lt;str&gt;</dt> 
<dd>define output format, either 'tab' or 'sam' (tab)</dd> 
<dt><b>--tab-fmt-cols</b> &lt;str&gt;</dt> 
<dd>columns in tabular format, comma separated default: readID,seqID,taxID,score,2ndBestScore,hitLength,queryLength,numMatches</dd> 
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
<dd>(Note: for <b>--un</b>, <b>--al</b>, <b>--un-conc</b>, or <b>--al-conc</b>, add '-gz' to the option name, e.g. <b>--un-gz</b> &lt;path&gt;, to gzip compress output, or add '-bz2' to bzip2 compress output.) <b>--quiet</b> print nothing to stderr except serious errors <b>--met-file</b> &lt;path&gt; send metrics to file at &lt;path&gt; (off) <b>--met-stderr</b> send metrics to stderr (off) <b>--met</b> &lt;int&gt; report internal counters &amp; metrics every &lt;int&gt; secs (1)</dd> 
 
<dd>Performance:</dd></dl>
<p><b>-o</b>/--offrate &lt;int&gt; override offrate of index; must be &gt;= index's offrate</p>
<p><b>-p</b>/--threads &lt;int&gt; number of alignment threads to launch (1)</p>
<dl> 
<dt><b>--mm</b></dt> 
<dd>use memory-mapped I/O for index; many instances can share</dd>
<dd>Other:</dd></dl>
<dl> 
<dt><b>--qc-filter</b></dt> 
<dd>filter out reads that are bad according to QSEQ filter</dd> 
<dt><b>--seed</b> &lt;int&gt;</dt> 
<dd>seed for random number generator (0)</dd>
</dl>
<p><b>--non-deterministic</b> seed rand. gen. arbitrarily instead of using read attributes</p>
<dl> 
<dt><b>--version</b></dt> 
<dd>print version information and quit</dd> 
<dt><b>-h</b>/--help</dt> 
<dd>print this usage message</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
