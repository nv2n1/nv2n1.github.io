---
title: "htseq-qa(1)"
name: "htseq-qa"
section: "1"
letter: "h"
url: "/docs/linux/man/1-htseq-qa/"
description: "htseq-qa – Perform simple quality assessment of high-throughput sequencing reads"
---

<p>htseq-qa – Perform simple quality assessment of high-throughput sequencing reads</p>
<p>The Python script <b>htseq-qa</b> takes a file with sequencing reads (either raw or aligned reads) and produces a PDF file with useful plots to assess the technical quality of a run.</p> <h2>PLOT</h2>
<p>Here is a typical plot: [image]</p>
<p>The plot is made from a SAM file, which contained aligned and unalignable reads. The left column is made from the non-aligned, the right column from the aligned reads. The header informs you about the name of the SAM file, and the number of reads.</p>
<p>The upper row shows how often which base was called for each position in the read. In this sample, the non-alignable reads have a clear excess in A. The aligned reads have a balance between complementing reads: A and C (reddish colours) have equal levels, and so do C and G (greenish colours). The sequences seem to be AT rich. Furthermore, nearly all aligned reads start with a T, followed by an A, and then, a C in 70% and an A in 30% of the reads. Such an imbalance would be reason for concern if it has no good explanation. Here, the reason is that the fragmentation of the sample was done by enzyme digestion.</p>
<p>The lower half shows the abundance of base-call quality scores at the different positions in the read. Nearly all aligned reads have a quality of 34 over their whole length, while for the non-aligned reads, some reads have lower quality scores towards their ends.</p> <h2>USAGE</h2>
<p>Note that <b>htseq-qa</b> needs matplotlib to produce the plot, so you need to install this module, as described <i>here</i> on the matplotlib web site.</p>
<p>After you have installed HTSeq (see install) and matplotlib, you can run <b>htseq-qa</b> from the command line:</p> 
<pre>htseq-qa [options] read_file
</pre>
<p>If the file <b>htseq-qa</b> is not in your path, you can, alternatively, call the script with</p> 
<pre>python -m HTSeq.scripts.qa [options] read_file
</pre>
<p>The <i>read_file</i> is either a FASTQ file or a SAM file. For a SAM file, a plot with two columns is produced as above, for a FASTQ file, you get only one column.</p>
<p>The output is written into a file with the same name as <i>read_file</i>, with the suffix <b>.pdf</b> added. View it with a PDF viewer such as the Acrobat Reader.</p> <h3>Options</h3> <dl> 
<dt><b>-t &lt;type&gt;, --type=&lt;type&gt;</b></dt> 
<dd>The file type of the <i>read_file</i>. Supported values for <i>&lt;type&gt;</i> are:</dd>
</dl> <ul> <li><b>sam</b>: a SAM file (Note that the <i>SAMtools</i> contain Perl scripts to convert most alignment formats to SAM)</li> <li><b>solexa-export</b>: an <b>_export.txt</b> file as produced by the SolexaPipeline software after aligning with Eland (<b>htseq-qa</b> expects the new Solexa quality encoding as produced by version 1.3 or newer of the SolexaPipeline)</li> <li><b>fastq</b>: a FASTQ file with standard (Sanger or Phred) quality encoding</li> <li><b>solexa-fastq</b>: a FASTQ file with Solexa quality encoding, as produced by the SolexaPipeline after base-calling with Bustard (<b>htseq-qa</b> expects the new Solexa quality encoding as produced by version 1.3 or newer of the SolexaPipeline)</li>
</ul>
<dl> 
<dt><b>-o &lt;outfile&gt;, --outfile=&lt;outfile&gt;</b></dt> 
<dd>output filename (default is <i>&lt;read_file&gt;``</i>.pdf``)</dd>
</dl><dl> 
<dt><b>-r &lt;readlen&gt;, --readlength=&lt;readlen&gt;</b></dt> 
<dd>the maximum read length (when not specified, the script guesses from the file</dd>
</dl><dl> 
<dt><b>-g &lt;gamma&gt;, --gamma=&lt;gamma&gt;</b></dt> 
<dd>the gamma factor for the contrast adjustment of the quality score plot</dd>
</dl><dl> 
<dt><b>-n, --nosplit</b></dt> 
<dd>do not split reads in unaligned and aligned ones, i.e., produce a one-column plot</dd>
</dl><dl> 
<dt><b>-m, --maxqual</b></dt> 
<dd>the maximum quality score that appears in the data (default: 40)</dd>
</dl><dl> 
<dt><b>-h, --help</b></dt> 
<dd>Show a usage summary and exit</dd>
</dl><h2>AUTHOR</h2>
<p>Simon Anders</p> <h2>COPYRIGHT</h2>
<p>2017, Simon Anders</p>
