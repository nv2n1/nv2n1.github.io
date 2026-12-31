---
title: "faidx(5)"
name: "faidx"
section: "5"
letter: "f"
url: "/docs/linux/man/5-faidx/"
description: "faidx – an index enabling random access to FASTA and FASTQ files"
---

<p>faidx – an index enabling random access to FASTA and FASTQ files</p> <h2>SYNOPSIS</h2>
<pre><code>file.fa.fai, file.fasta.fai, file.fq.fai, file.fastq.fai</code></pre><h2>DESCRIPTION</h2>
<p>Using an <b>fai index</b> file in conjunction with a FASTA/FASTQ file containing reference sequences enables efficient access to arbitrary regions within those reference sequences. The index file typically has the same filename as the corresponding FASTA/FASTQ file, with <b>.fai</b> appended.</p>
<p>An <b>fai index</b> file is a text file consisting of lines each with five TAB-delimited columns for a FASTA file and six for FASTQ:</p>
<table> <tr> <td><b>NAME</b></td> <td>Name of this reference sequence</td> </tr> <tr> <td><b>LENGTH</b></td> <td>Total length of this reference sequence, in bases</td> </tr> <tr> <td><b>OFFSET</b></td> <td>Offset in the FASTA/FASTQ file of this sequence's first base</td> </tr> <tr> <td><b>LINEBASES</b></td> <td>The number of bases on each line</td> </tr> <tr> <td><b>LINEWIDTH</b></td> <td>The number of bytes in each line, including the newline</td> </tr> <tr> <td><b>QUALOFFSET</b></td> <td>Offset of sequence's first quality within the FASTQ file</td> </tr>
</table>
<p>The <b>NAME</b> and <b>LENGTH</b> columns contain the same data as would appear in the <b>SN</b> and <b>LN</b> fields of a SAM <b>@SQ</b> header for the same reference sequence.</p>
<p>The <b>OFFSET</b> column contains the offset within the FASTA/FASTQ file, in bytes starting from zero, of the first base of this reference sequence, i.e., of the character following the newline at the end of the header line (the &quot;<b>&gt;</b>&quot; line in FASTA, &quot;<b>@</b>&quot; in FASTQ). Typically the lines of a <b>fai index</b> file appear in the order in which the reference sequences appear in the FASTA/FASTQ file, so <b>.fai</b> files are typically sorted according to this column.</p>
<p>The <b>LINEBASES</b> column contains the number of bases in each of the sequence lines that form the body of this reference sequence, apart from the final line which may be shorter. The <b>LINEWIDTH</b> column contains the number of <i>bytes</i> in each of the sequence lines (except perhaps the final line), thus differing from <b>LINEBASES</b> in that it also counts the bytes forming the line terminator.</p>
<p>The <b>QUALOFFSET</b> works the same way as <b>OFFSET</b> but for the first quality score of this reference sequence. This would be the first character following the newline at the end of the &quot;<b>+</b>&quot; line. For FASTQ files only.</p> <h3>FASTA Files</h3>
<p>In order to be indexed with <b>samtools faidx</b>, a FASTA file must be a text file of the form</p>

<p>&gt;<i>name</i> [<i>description</i>...]
<br/>
ATGCATGCATGCATGCATGCATGCATGCAT
<br/>
GCATGCATGCATGCATGCATGCATGCATGC
<br/>
ATGCAT
<br/>
&gt;<i>name</i> [<i>description</i>...]
<br/>
ATGCATGCATGCAT
<br/>
GCATGCATGCATGC
<br/>
[...]</p>
<p>In particular, each reference sequence must be &quot;well-formatted&quot;, i.e., all of its sequence lines must be the same length, apart from the final sequence line which may be shorter. (While this sequence line length must be the same within each sequence, it may vary between different reference sequences in the same FASTA file.)</p>
<p>This also means that although the FASTA file may have Unix- or Windows-style or other line termination, the newline characters present must be consistent, at least within each reference sequence.</p>
<p>The <b>samtools</b> implementation uses the first word of the &quot;<b>&gt;</b>&quot; header line text (i.e., up to the first whitespace character, having skipped any initial whitespace after the &quot;&gt;&quot;) as the <b>NAME</b> column.</p> <h3>FASTQ Files</h3>
<p>FASTQ files for indexing work in the same way as the FASTA files.</p>

<p>@<i>name</i> [<i>description...]</i>
<br/>
ATGCATGCATGCATGCATGCATGCATGCAT
<br/>
GCATGCATGCATGCATGCATGCATGCATGC
<br/>
ATGCAT
<br/>
+
<br/>
FFFA@@FFFFFFFFFFHHB:::@BFFFFGG
<br/>
HIHIIIIIIIIIIIIIIIIIIIIIIIFFFF
<br/>
8011&lt;&lt;
<br/>
@<i>name</i> [<i>description...]</i>
<br/>
ATGCATGCATGCAT
<br/>
GCATGCATGCATGC
<br/>
+
<br/>
IIA94445EEII==
<br/>
=&gt;IIIIIIIIICCC
<br/>
[...]</p>
<p>Quality lines must be wrapped at the same length as the corresponding sequence lines.</p> <h2>EXAMPLE</h2>
<p>For example, given this FASTA file</p>

<p>&gt;one
<br/>
ATGCATGCATGCATGCATGCATGCATGCAT
<br/>
GCATGCATGCATGCATGCATGCATGCATGC
<br/>
ATGCAT
<br/>
&gt;two another chromosome
<br/>
ATGCATGCATGCAT
<br/>
GCATGCATGCATGC
</p>
<p>formatted with Unix-style (LF) line termination, the corresponding fai index would be</p> <table> <tr> <td>one</td> <td style="text-align: right;">66</td> <td style="text-align: right;">5</td> <td style="text-align: right;">30</td> <td style="text-align: right;">31</td> </tr> <tr> <td>two</td> <td style="text-align: right;">28</td> <td style="text-align: right;">98</td> <td style="text-align: right;">14</td> <td style="text-align: right;">15</td> </tr>
</table> <p>If the FASTA file were formatted with Windows-style (CR-LF) line termination, the fai index would be</p> <table> <tr> <td>one</td> <td style="text-align: right;">66</td> <td style="text-align: right;">6</td> <td style="text-align: right;">30</td> <td style="text-align: right;">32</td> </tr> <tr> <td>two</td> <td style="text-align: right;">28</td> <td style="text-align: right;">103</td> <td style="text-align: right;">14</td> <td style="text-align: right;">16</td> </tr>
</table> <p>An example FASTQ file</p>

<p>@fastq1
<br/>
ATGCATGCATGCATGCATGCATGCATGCAT
<br/>
GCATGCATGCATGCATGCATGCATGCATGC
<br/>
ATGCAT
<br/>
+
<br/>
FFFA@@FFFFFFFFFFHHB:::@BFFFFGG
<br/>
HIHIIIIIIIIIIIIIIIIIIIIIIIFFFF
<br/>
8011&lt;&lt;
<br/>
@fastq2
<br/>
ATGCATGCATGCAT
<br/>
GCATGCATGCATGC
<br/>
+
<br/>
IIA94445EEII==
<br/>
=&gt;IIIIIIIIICCC
</p>
<p>Formatted with Unix-style line termination would give this fai index</p> <table> <tr> <td>fastq1</td> <td style="text-align: right;">66</td> <td style="text-align: right;">8</td> <td style="text-align: right;">30</td> <td style="text-align: right;">31</td> <td style="text-align: right;">79</td> </tr> <tr> <td>fastq2</td> <td style="text-align: right;">28</td> <td style="text-align: right;">156</td> <td style="text-align: right;">14</td> <td style="text-align: right;">15</td> <td style="text-align: right;">188</td> </tr>
</table> <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<dl> 
<dt>https://en.wikipedia.org/wiki/FASTA_format</dt> 
 
<dt>https://en.wikipedia.org/wiki/FASTQ_format</dt> 
<dd> <p>Further description of the FASTA and FASTQ formats</p> </dd>
</dl>
