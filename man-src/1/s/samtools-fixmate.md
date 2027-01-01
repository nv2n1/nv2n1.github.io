---
title: "samtools-fixmate(1)"
name: "samtools-fixmate"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-fixmate/"
description: "samtools-fixmate – fills in mate coordinates and insert size fields."
---

<p>samtools-fixmate – fills in mate coordinates and insert size fields.</p> <h2>SYNOPSIS</h2>
<pre><code>samtools fixmate [-rpcmu] [-O format] in.nameSrt.bam out.bam</code></pre><h2>DESCRIPTION</h2>
<p>Fill in mate coordinates, ISIZE and mate related flags from a name-sorted or name-collated alignment.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r</b></dt> 
<dd>Remove secondary and unmapped reads. If one of a pair is removed, the PAIRED flag will not be unset on the remaining read. This is a change from the older behaviour in samtools versions up to 1.20.</dd> 
<dt><b>-p</b></dt> 
<dd>Disable FR proper pair check.</dd> 
<dt><b>-c</b></dt> 
<dd>Add template cigar ct tag.</dd> 
<dt><b>-m</b></dt> 
<dd>Add ms (mate score) tags. These are used by <b>markdup</b> to select the best reads to keep.</dd> 
<dt><b>-M</b></dt> 
<dd>Fix any base modification tags (MM, ML and MN). If we have secondary alignments with hard-clipping and the hard clipped reads do not have an MN tag then we use the base modification tags in the primary alignment to clip the secondary alignment modifications, adding MN tags in the process. <p>This also does other sanity checks on the consistency of these tags.</p> </dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed BAM or CRAM.</dd> 
<dt><b>-O </b><i>FORMAT</i></dt> 
<dd>Write the final output as <b>sam</b>, <b>bam</b>, or <b>cram</b>. <p>By default, samtools tries to select a format based on the output filename extension; if output is to standard output or no format can be deduced, <b>bam</b> is selected.</p> </dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].</dd> 
<dt><b>-z </b><i>FLAGs</i><b>, --sanitize </b><i>FLAGs</i></dt> 
<dd>Perform basic sanitizing of records. <i>FLAGs</i> is a comma-separated list of keywords, defined in the <i>samtools-view</i>(1) man page. By default all FLAGs are enabled. Use <b>-z off</b> to disable this.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-markdup</i>(1), <i>samtools-sort</i>(1), <i>samtools-collate</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
