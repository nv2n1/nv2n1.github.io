---
title: "samtools-fqidx(1)"
name: "samtools-fqidx"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-fqidx/"
description: "samtools-fqidx – indexes or queries regions from a fastq file"
---

<p>samtools-fqidx – indexes or queries regions from a fastq file</p> <h2>SYNOPSIS</h2>
<pre><code>samtools fqidx ref.fastq [region1 [...]]</code></pre><h2>DESCRIPTION</h2>
<p>Index reference sequence in the FASTQ format or extract subsequence from indexed reference sequence. If no region is specified, <b>fqidx</b> will index the file and create <i>&lt;ref.fastq&gt;.fai</i> on the disk. If regions are specified, the subsequences will be retrieved and printed to stdout in the FASTQ format.</p>
<p>The input and output can be files compressed in the <b>BGZF</b> format. When output is compressed, the default compression level is 4.</p>
<p>The sequences in the input file should all have different names. If they do not, indexing will emit a warning about duplicate sequences and retrieval will only produce subsequences from the first sequence with the duplicated name.</p>
<p><b>samtools fqidx</b> should only be used on fastq files with a small number of entries. Trying to use it on a file containing millions of short sequencing reads will produce an index that is almost as big as the original file, and searches using the index will be very slow and use a lot of memory.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-o, --output </b><i>FILE</i></dt> 
<dd>Write FASTQ to file rather than to stdout. If <i>FILE</i> ends with .gz, .bgz or .bgzf then it will be <b>BGZF</b> compressed.</dd> 
<dt><b>-n, --length </b><i>INT</i></dt> 
<dd>Length for FASTQ sequence line wrapping. If zero, this means do not line wrap. Defaults to the line length in the input file.</dd> 
<dt><b>-c, --continue</b></dt> 
<dd>Continue working if a non-existent region is requested.</dd> 
<dt><b>-r, --region-file </b><i>FILE</i></dt> 
<dd>Read regions from a file. Format is chr:from-to, one per line.</dd> 
<dt><b>-i, --reverse-complement</b></dt> 
<dd>Output the sequence as the reverse complement. When this option is used, “/rc” will be appended to the sequence names. To turn this off or change the string appended, use the <b>--mark-strand</b> option.</dd> 
<dt><b>--mark-strand TYPE</b></dt> 
<dd>Append strand indicator to sequence name. TYPE can be one of:</dd>
</dl> <dl> 
<dt><b>rc</b></dt> 
<dd>Append '/rc' when writing the reverse complement. This is the default.</dd> 
<dt><b>no</b></dt> 
<dd>Do not append anything.</dd> 
<dt><b>sign</b></dt> 
<dd>Append '(+)' for forward strand or '(-)' for reverse complement. This matches the output of “bedtools getfasta -s”.</dd> 
<dt><b>custom,&lt;pos&gt;,&lt;neg&gt;</b></dt> 
<dd>Append string &lt;pos&gt; to names when writing the forward strand and &lt;neg&gt; when writing the reverse strand. Spaces are preserved, so it is possible to move the indicator into the comment part of the description line by including a leading space in the strings &lt;pos&gt; and &lt;neg&gt;.</dd>
</dl> <dl> 
<dt><b>--fai-idx FILE</b></dt> 
<dd>Read/Write to specified index file.</dd> 
<dt><b>--gzi-idx FILE</b></dt> 
<dd>Read/Write to specified compressed file index (used with .gz files).</dd> 
<dt><b>-h, --help</b></dt> 
<dd>Print help message and exit.</dd> 
<dt><b>--output-fmt-option </b><i>OPT=VAL</i></dt> 
<dd>Set the output format options, level=0..9 for compression level 0 to 9.</dd> 
<dt><b>--write-index</b></dt> 
<dd>Create index for the output sequence data along with the output, in same path as &lt;output name&gt;.fai, &lt;outputname&gt;.gzi. This option is valid only for file output.</dd> 
<dt><b>-@, --threads </b><i>N</i></dt> 
<dd>Set the number of extra threads for operations on compressed files.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li, with modifications by Andrew Whitwham and Robert Davies, all from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-faidx</i>(1), <i>samtools-fasta</i>(1), <i>samtools-fastq</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
