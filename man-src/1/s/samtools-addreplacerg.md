---
title: "samtools-addreplacerg(1)"
name: "samtools-addreplacerg"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-addreplacerg/"
description: "samtools-addreplacerg – adds or replaces read group tags"
---

<p>samtools-addreplacerg – adds or replaces read group tags</p> <h2>SYNOPSIS</h2>
<pre><code>samtools addreplacerg [-r rg-line | -R rg-ID] [-m mode] [-u] [-o out.bam] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>Adds or replaces read group tags in a file. Also allows for adding and updating @RG lines in the header.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-r </b><i>STRING</i></dt> 
<dd>Allows you to specify a read group line to append to the header and applies it to the reads specified by the -m option. If repeated it automatically adds in tabs between invocations.</dd> 
<dt><b>-R </b><i>STRING</i></dt> 
<dd>Allows you to specify the read group ID of an existing @RG line and applies it to the reads specified.</dd> 
<dt><b>-m </b><i>MODE</i></dt> 
<dd>If you choose orphan_only then existing RG tags are not overwritten, if you choose overwrite_all, existing RG tags are overwritten. The default is overwrite_all.</dd> 
<dt><b>-o </b><i>STRING</i></dt> 
<dd>Write the final output to STRING. The default is to write to stdout. <p>By default, samtools tries to select a format based on the output filename extension; if output is to standard output or no format can be deduced, <b>sam</b> is selected.</p> </dd> 
<dt><b>-u</b></dt> 
<dd>Output uncompressed SAM, BAM or CRAM.</dd> 
<dt><b>-w</b></dt> 
<dd>Overwrite an existing @RG line, if a new one with the same ID value is provided.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.</dd> 
<dt><b>-@, --threads </b><i>INT</i></dt> 
<dd>Number of input/output compression threads to use in addition to main thread [0].  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Martin Pollard from the Sanger Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1), <i>samtools-split</i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
