---
title: "yara_mapper(1)"
name: "yara_mapper"
section: "1"
letter: "y"
url: "/docs/linux/man/1-yara_mapper/"
description: "yara_mapper – Yara Mapper"
---

<p>yara_mapper – Yara Mapper</p> <h2>SYNOPSIS</h2>
<pre><code>yara_mapper [OPTIONS] &lt;REFERENCE INDEX PREFIX&gt; &lt;SE-READS FILE&gt;
yara_mapper [OPTIONS] &lt;REFERENCE INDEX PREFIX&gt; &lt;PE-READS FILE 1&gt; &lt;PE-READS FILE 2&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Yara - Yet Another Read Aligner.</p>
<p>See <i>https://www.seqan.de/apps/yara</i> for more information.</p>
<p>(c) Copyright 2011-2026 by Enrico Siragusa.</p>
<p>(c) Copyright 2013 by NVIDIA Corporation.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>REFERENCE_INDEX_PREFIX</b> <i>INPUT_PREFIX</i></dt> 
<dd>An indexed reference genome.</dd> 
<dt><b>READS_FILE</b> List of <i>INPUT_FILE</i>'s</dt> 
<dd>Either one single-end or two paired-end / mate-pair read files. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Displays global statistics.</dd> 
<dt><b>-vv</b>, <b>--very-verbose</b></dt> 
<dd>Displays extensive statistics for each batch of reads.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--output-file</b> <i>OUTPUT_FILE</i></dt> 
<dd>Specify an output file. Default: write the file to standard output. Valid filetypes are: <i>.sam[.*]</i> and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-f</b>, <b>--output-format</b> <i>STRING</i></dt> 
<dd>Specify an output format. Note: when specifying the option --output-file, the output format is taken from the filename extension. One of <i>bam</i>, <i>sam</i>, <i>sam.bgzf</i>, <i>sam.gz</i>, and <i>sam.bz2</i>. Default: <i>sam</i>.</dd> 
<dt><b>-rg</b>, <b>--read-group</b> <i>STRING</i></dt> 
<dd>Specify a read group for all records in the SAM/BAM file. Default: <i>none</i>.</dd> 
<dt><b>-sm</b>, <b>--secondary-matches</b> <i>STRING</i></dt> 
<dd>Specify whether to output secondary matches in the XA tag of the primary alignment, as separate secondary records, or to omit them. One of <i>tag</i>, <i>record</i>, and <i>omit</i>. Default: <i>tag</i>.</dd> 
<dt><b>-as</b>, <b>--align-secondary</b></dt> 
<dd>Compute and output co- and suboptimal match alignments. Ignored if '-sa omit' is set.</dd> 
<dt><b>-ra</b>, <b>--rabema-alignments</b></dt> 
<dd>Output alignments compatible with the Read Alignment BEnchMArk (RABEMA).</dd>
</dl> <h3>Mapping Options:</h3>
<dl> 
<dt><b>-e</b>, <b>--error-rate</b> <i>INTEGER</i></dt> 
<dd>Consider alignments within this percentual number of errors. Increase this threshold to increase the number of mapped reads. Decrease this threshold to decrease the runtime. In range [0..10]. Default: <i>5</i>.</dd> 
<dt><b>-s</b>, <b>--strata-rate</b> <i>INTEGER</i></dt> 
<dd>Consider suboptimal alignments within this percentual number of errors from the optimal alignment. Increase this threshold to increase the number of alternative alignments at the expense of runtime. In range [0..10].</dd> 
<dt><b>-sc</b>, <b>--strata-count</b> <i>INTEGER</i></dt> 
<dd>Consider suboptimal alignments within this absolute number of errors from the optimal alignment. Increase this threshold to increase the number of alternative alignments at the expense of runtime. In range [0..127].</dd> 
<dt><b>-y</b>, <b>--sensitivity</b> <i>STRING</i></dt> 
<dd>Sensitivity with respect to edit distance. Full sensitivity guarantees to find all considered alignments but increases runtime, low sensitivity decreases runtime by breaking such guarantee. One of <i>low</i>, <i>high</i>, and <i>full</i>. Default: <i>high</i>.</dd>
</dl> <h3>Paired-End Mapping Options:</h3>
<dl> 
<dt><b>-ll</b>, <b>--library-length</b> <i>INTEGER</i></dt> 
<dd>Expected library length. Default: autodetected. In range [1..inf].</dd> 
<dt><b>-ld</b>, <b>--library-deviation</b> <i>INTEGER</i></dt> 
<dd>Deviation from the expected library length. Default: autodetected. In range [1..inf].</dd> 
<dt><b>-i</b>, <b>--indel-rate</b> <i>INTEGER</i></dt> 
<dd>Rescue unaligned ends within this percentual number of indels. In range [0..50]. Default: <i>25</i>.</dd> 
<dt><b>-ni</b>, <b>--no-indels</b></dt> 
<dd>Turn off the rescue of unaligned ends containing indels.</dd>
</dl> <h3>Performance Options:</h3>
<dl> 
<dt><b>-t</b>, <b>--threads</b> <i>INTEGER</i></dt> 
<dd>Specify the number of threads to use. In range [1..2048]. Default: <i>8</i>.</dd>
</dl>
