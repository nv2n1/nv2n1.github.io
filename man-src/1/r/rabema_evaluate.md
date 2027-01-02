---
title: "rabema_evaluate(1)"
name: "rabema_evaluate"
section: "1"
letter: "r"
url: "/docs/linux/man/1-rabema_evaluate/"
description: "rabema_evaluate – RABEMA Evaluation"
---

<p>rabema_evaluate – RABEMA Evaluation</p> <h2>SYNOPSIS</h2>
<pre><code>rabema_evaluate [OPTIONS] --reference REF.fa --in-gsi IN.gsi --in-bam MAPPING.{sam,bam}</code></pre><h2>DESCRIPTION</h2>
<p>Compare the SAM/bam output <i>MAPPING.sam</i>/<i>MAPPING.bam</i> of any read mapper against the RABEMA gold standard previously built with <b>rabema_build_gold_standard</b>. The input is a reference FASTA file, a gold standard interval (GSI) file and the SAM/BAM input to evaluate.</p>
<p>The input SAM/BAM file must be <i>sorted by queryname</i>. The program will create a FASTA index file <i>REF.fa.fai</i> for fast random access to the reference.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Enable verbose output.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Enable even more verbose output.</dd>
</dl> <h3>Input / Output:</h3>
<dl> 
<dt><b>-r</b>, <b>--reference</b> <i>INPUT_FILE</i></dt> 
<dd>Path to load reference FASTA from. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-g</b>, <b>--in-gsi</b> <i>INPUT_FILE</i></dt> 
<dd>Path to load gold standard intervals from. If compressed using gzip, the file will be decompressed on the fly. Valid filetype is: <i>.gsi[.*]</i>, where * is any of the following extensions: <i>gz</i> for transparent (de)compression.</dd> 
<dt><b>-b</b>, <b>--in-bam</b> <i>INPUT_FILE</i></dt> 
<dd>Path to load the read mapper SAM or BAM output from. Valid filetypes are: <i>.sam[.*]</i> and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>--out-tsv</b> <i>OUTPUT_FILE</i></dt> 
<dd>Path to write the statistics to as TSV. Valid filetype is: <i>.rabema_report_tsv</i>.</dd> 
<dt><b>--dont-check-sorting</b></dt> 
<dd>Do not check sortedness (by name) of input SAM/BAM files. This is required if the reads are not sorted by name in the original FASTQ files. Files from the SRA and ENA generally are sorted.</dd>
</dl> <h3>Benchmark Parameters:</h3>
<dl> 
<dt><b>--oracle-mode</b></dt> 
<dd>Enable oracle mode. This is used for simulated data when the input GSI file gives exactly one position that is considered as the true sample position. For simulated data.</dd> 
<dt><b>--only-unique-reads</b></dt> 
<dd>Consider only reads that a single alignment in the mapping result file. Useful for precision computation.</dd> 
<dt><b>--match-N</b></dt> 
<dd>When set, N matches all characters without penalty.</dd> 
<dt><b>--distance-metric</b> <i>STRING</i></dt> 
<dd>Set distance metric. Valid values: hamming, edit. Default: edit. One of <i>hamming</i> and <i>edit</i>. Default: <i>edit</i>.</dd> 
<dt><b>-e</b>, <b>--max-error</b> <i>INTEGER</i></dt> 
<dd>Maximal error rate to build gold standard for in percent. This parameter is an integer and relative to the read length. The error rate is ignored in oracle mode, here the distance of the read at the sample position is taken, individually for each read. Default: 0 Default: <i>0</i>.</dd> 
<dt><b>-c</b>, <b>--benchmark-category</b> <i>STRING</i></dt> 
<dd>Set benchmark category. One of {all, all-best, any-best. Default: all One of <i>all</i>, <i>all-best</i>, and <i>any-best</i>. Default: <i>all</i>.</dd> 
<dt><b>--trust-NM</b></dt> 
<dd>When set, we trust the alignment and distance from SAM/BAM file and no realignment is performed. Off by default.</dd> 
<dt><b>--extra-pos-tag</b> <i>STRING</i></dt> 
<dd>If the CIGAR string is absent, the missing alignment end position can be provided by this BAM tag.</dd> 
<dt><b>--ignore-paired-flags</b></dt> 
<dd>When set, we ignore all SAM/BAM flags related to pairing. This is necessary when analyzing SAM from SOAP's soap2sam.pl script.</dd> 
<dt><b>--DONT-PANIC</b></dt> 
<dd>Do not stop program execution if an additional hit was found that indicates that the gold standard is incorrect.</dd>
</dl> <h3>Logging:</h3>
<dl> 
<dt><b>--show-missed-intervals</b></dt> 
<dd>Show details for each missed interval from the GSI.</dd> 
<dt><b>--show-invalid-hits</b></dt> 
<dd>Show details for invalid hits (with too high error rate).</dd> 
<dt><b>--show-additional-hits</b></dt> 
<dd>Show details for additional hits (low enough error rate but not in gold standard.</dd> 
<dt><b>--show-hits</b></dt> 
<dd>Show details for hit intervals.</dd> 
<dt><b>--show-try-hit</b></dt> 
<dd>Show details for each alignment in SAM/BAM input.   <p>The occurrence of &quot;invalid&quot; hits in the read mapper's output is not an error. If there are additional hits, however, this shows an error in the gold standard.</p> </dd>
</dl> <h2>RETURN VALUES</h2>
<p>A return value of 0 indicates success, any other value indicates an error.</p> <h2>MEMORY REQUIREMENTS</h2>
<p>From version 1.1, great care has been taken to keep the memory requirements as low as possible.</p>
<p>The evaluation step needs to store the whole reference sequence in memory but little more memory. So, for the human genome, the memory requirements are below 4 GB, regardless of the size of the GSI or SAM/BAM file.</p> <h2>REFERENCES</h2>
<p>M. Holtgrewe, A.-K. Emde, D. Weese and K. Reinert. A Novel And Well-Defined Benchmarking Method For Second Generation Read Mapping, BMC Bioinformatics 2011, 12:210.</p>
<dl> 
<dt><i>https://www.seqan.de/rabema</i></dt> 
<dd>RABEMA Homepage</dd> 
<dt><i>https://www.seqan.de/mason</i></dt> 
<dd>Mason Homepage</dd>
</dl>
