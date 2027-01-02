---
title: "sak(1)"
name: "sak"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sak/"
description: "sak – Slicing and dicing of FASTA/FASTQ files.."
---

<p>sak – Slicing and dicing of FASTA/FASTQ files..</p> <h2>SYNOPSIS</h2>
<pre><code>sak [OPTIONS] [-o OUT.{fa,fq}] IN.{fa,fq}</code></pre><h2>DESCRIPTION</h2>
<p>&quot;It slices, it dices and it makes the laundry!&quot;</p>
<p>Original SAK tool by David Weese. Rewrite by Manuel Holtgrewe.</p> <h2>REQUIRED ARGUMENTS</h2>
<dl> 
<dt><b>IN</b> <i>INPUT_FILE</i></dt> 
<dd>Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.gbk[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, <i>.embl[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Display the help message.</dd> 
<dt><b>--version</b></dt> 
<dd>Display version information.</dd>
</dl> <h3>Output Options:</h3>
<dl> 
<dt><b>-o</b>, <b>--out-path</b> <i>OUTPUT_FILE</i></dt> 
<dd>Path to the resulting file. If omitted, result is printed to stdout in FastQ format. Valid filetypes are: <i>.sam[.*]</i>, <i>.raw[.*]</i>, <i>.frn[.*]</i>, <i>.fq[.*]</i>, <i>.fna[.*]</i>, <i>.ffn[.*]</i>, <i>.fastq[.*]</i>, <i>.fasta[.*]</i>, <i>.fas[.*]</i>, <i>.faa[.*]</i>, <i>.fa[.*]</i>, and <i>.bam</i>, where * is any of the following extensions: <i>gz</i>, <i>bz2</i>, and <i>bgzf</i> for transparent (de)compression.</dd> 
<dt><b>-rc</b>, <b>--revcomp</b></dt> 
<dd>Reverse-complement output.</dd> 
<dt><b>-l</b>, <b>--max-length</b> <i>INTEGER</i></dt> 
<dd>Maximal number of sequence characters to write out.</dd>
</dl> <h3>Filter Options:</h3>
<dl> 
<dt><b>-s</b>, <b>--sequence</b> List of <i>INTEGER</i>'s</dt> 
<dd>Select the given sequence for extraction by 0-based index.</dd> 
<dt><b>-sn</b>, <b>--sequence-name</b> List of <i>STRING</i>'s</dt> 
<dd>Select sequence with name prefix being <i>NAME</i>.</dd> 
<dt><b>-ss</b>, <b>--sequences</b> List of <i>STRING</i>'s</dt> 
<dd>Select sequences <i>from</i>-<i>to</i> where <i>from</i> and <i>to</i> are 0-based indices.</dd> 
<dt><b>-i</b>, <b>--infix</b> List of <i>STRING</i>'s</dt> 
<dd>Select characters <i>from</i>-<i>to</i> where <i>from</i> and <i>to</i> are 0-based indices.</dd> 
<dt><b>-ll</b>, <b>--line-length</b> <i>INTEGER</i></dt> 
<dd>Set line length in output file. See section <i>Line Length</i> for details. In range [-1..inf].</dd>
</dl> <h2>LINE LENGTH</h2>
<p>You can use the setting <b>--line-length</b> for setting the resulting line length. By default, sequences in FASTA files are written with at most 70 characters per line and sequences in FASTQ files are written without any line breaks. The quality sequence in FASTQ file is written in the same way as the residue sequence.</p>
<p>The default is selected with a <b>--line-length</b> value of <i>-1</i> and line breaks can be disabled with a value of <i>0</i>.</p> <h2>USAGE EXAMPLES</h2>
<dl> 
<dt><b>sak</b> <b>-s</b> <i>10</i> <i>IN.fa</i></dt> 
<dd>Cut out 11th sequence from <i>IN.fa</i> and write to stdout as FASTA.</dd> 
<dt><b>sak</b> <b>-ss</b> <i>10-12</i> <b>-ss</b> <i>100-200</i> <i>IN.fq</i></dt> 
<dd>Cut out 11th up to and including 12th and 101th up to and including 199th sequence from <i>IN.fq</i> and write to stdout as FASTA.</dd>
</dl>
