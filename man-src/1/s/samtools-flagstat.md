---
title: "samtools-flagstat(1)"
name: "samtools-flagstat"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-flagstat/"
description: "samtools-flagstat – counts the number of alignments for each FLAG type"
---

<p>samtools-flagstat – counts the number of alignments for each FLAG type</p> <h2>SYNOPSIS</h2>
<pre><code>samtools flagstat in.sam|in.bam|in.cram</code></pre><h2>DESCRIPTION</h2>
<p>Does a full pass through the input file to calculate and print statistics to stdout.</p>
<p>Provides counts for each of 13 categories based primarily on bit flags in the FLAG field. Information on the meaning of the flags is given in the SAM specification document &lt;https://samtools.github.io/hts-specs/SAMv1.pdf&gt;.</p>
<p>Each category in the output is broken down into QC pass and QC fail. In the default output format, these are presented as &quot;#PASS + #FAIL&quot; followed by a description of the category.</p>
<p>The first row of output gives the total number of reads that are QC pass and fail (according to flag bit 0x200). For example:</p>
<p> <br/> 122 + 28 in total (QC-passed reads + QC-failed reads)</p>
<p>Which would indicate that there are a total of 150 reads in the input file, 122 of which are marked as QC pass and 28 of which are marked as &quot;not passing quality controls&quot;</p>
<p>Following this, additional categories are given for reads which are:</p>
 <dl> 
<dt>primary</dt> 
<dd>neither 0x100 (SECONDARY) nor 0x800 (SUPPLEMENTARY) bit set</dd> 
<dt>secondary</dt> 
<dd>0x100 (SECONDARY) bit set</dd> 
<dt>supplementary</dt> 
<dd>0x800 (SUPPLEMENTARY) bit set</dd> 
<dt>duplicates</dt> 
<dd>0x400 (DUP) bit set</dd> 
<dt>primary duplicates</dt> 
<dd>0x400 (DUP) bit set and neither 0x100 (SECONDARY) nor 0x800 (SUPPLEMENTARY) bit set</dd> 
<dt>mapped</dt> 
<dd>0x4 (UNMAP) bit not set</dd> 
<dt>primary mapped</dt> 
<dd>0x4 (UNMAP), 0x100 (SECONDARY) and 0x800 (SUPPLEMENTARY) bits not set</dd> 
<dt>paired in sequencing</dt> 
<dd>0x1 (PAIRED) bit set</dd> 
<dt>read1</dt> 
<dd>both 0x1 (PAIRED) and 0x40 (READ1) bits set</dd> 
<dt>read2</dt> 
<dd>both 0x1 (PAIRED) and 0x80 (READ2) bits set</dd> 
<dt>properly paired</dt> 
<dd>both 0x1 (PAIRED) and 0x2 (PROPER_PAIR) bits set and 0x4 (UNMAP) bit not set</dd> 
<dt>with itself and mate mapped</dt> 
<dd>0x1 (PAIRED) bit set and neither 0x4 (UNMAP) nor 0x8 (MUNMAP) bits set</dd> 
<dt>singletons</dt> 
<dd>both 0x1 (PAIRED) and 0x8 (MUNMAP) bits set and bit 0x4 (UNMAP) not set</dd>
</dl> 
<p>And finally, two rows are given that additionally filter on the reference name (RNAME), mate reference name (MRNM), and mapping quality (MAPQ) fields:</p>
 <dl> 
<dt>with mate mapped to a different chr</dt> 
<dd>0x1 (PAIRED) bit set and neither 0x4 (UNMAP) nor 0x8 (MUNMAP) bits set and MRNM not equal to RNAME</dd> 
<dt>with mate mapped to a different chr (mapQ&gt;=5)</dt> 
<dd>0x1 (PAIRED) bit set and neither 0x4 (UNMAP) nor 0x8 (MUNMAP) bits set and MRNM not equal to RNAME and MAPQ &gt;= 5</dd>
</dl>  <h2>ALTERNATIVE OUTPUT FORMATS</h2>
<p>The <b>-O</b> option can be used to select two alternative formats for the output.</p>
<p>Using <b>-O tsv</b> selects a tab-separated values format that can easily be imported into spreadsheet software. In this format the first column contains the values for QC-passed reads, the second column has the values for QC-failed reads and the third contains the category names.</p>
<p>Using <b>-O json</b> generates an ECMA-404 JSON data interchange format object &lt;https://www.json.org/&gt;. The top-level object contains two named objects <b>QC-passed reads</b> and <b>QC-failed reads</b>. These contain the various categories listed above as names and the corresponding count as value.</p>
<p>For the default format, <b>mapped</b> shows the count as a percentage of the total number of QC-passed or QC-failed reads after the category name. For example:</p>

<pre>32 + 0 mapped (94.12% : N/A)
</pre>
<p>The <b>properly paired</b> and <b>singletons</b> counts work in a similar way but the percentage is against the total number of QC-passed and QC-failed pairs. The <b>primary mapped</b> count is a percentage of the total number of QC-passed and QC-failed primary reads.</p>
<p>In the <b>tsv</b> and <b>json</b> formats, these percentages are listed in separate categories <b>mapped %</b>, <b>primary mapped %</b>, <b>properly paired %</b>, and <b>singletons %</b>. If the percentage cannot be calculated (because the total is zero) then in the <b>default</b> and <b>tsv</b> formats it will be reported as `N/A'. In the <b>json</b> format, it will be reported as a JSON `null' value.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-@ </b><i>INT</i></dt> 
<dd>Set number of additional threads to use when reading the file.</dd> 
<dt><b>-O </b><i>FORMAT</i></dt> 
<dd>Set the output format. <i>FORMAT</i> can be set to `default', `json' or `tsv' to select the default, JSON or tab-separated values output format. If this option is not used, the default format will be selected.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-idxstats</i>(1), <i>samtools-stats</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
