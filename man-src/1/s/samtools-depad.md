---
title: "samtools-depad(1)"
name: "samtools-depad"
section: "1"
letter: "s"
url: "/docs/linux/man/1-samtools-depad/"
description: "samtools-depad – convert padded BAM to unpadded BAM"
---

<p>samtools-depad – convert padded BAM to unpadded BAM</p> <h2>SYNOPSIS</h2>
<pre><code>samtools depad [-SsCu1] [-T ref.fa] [-o output] in.bam</code></pre><h2>DESCRIPTION</h2>
<p>Converts a BAM aligned against a padded reference to a BAM aligned against the depadded reference. The padded reference may contain verbatim &quot;*&quot; bases in it, but &quot;*&quot; bases are also counted in the reference numbering. This means that a sequence base-call aligned against a reference &quot;*&quot; is considered to be a cigar match (&quot;M&quot; or &quot;X&quot;) operator (if the base-call is &quot;A&quot;, &quot;C&quot;, &quot;G&quot; or &quot;T&quot;). After depadding the reference &quot;*&quot; bases are deleted and such aligned sequence base-calls become insertions. Similarly transformations apply for deletions and padding cigar operations.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>-S</b></dt> 
<dd>Ignored for compatibility with previous samtools versions. Previously this option was required if input was in SAM format, but now the correct format is automatically detected by examining the first few characters of input.</dd> 
<dt><b>-s</b></dt> 
<dd>Output in SAM format. The default is BAM.</dd> 
<dt><b>-C</b></dt> 
<dd>Output in CRAM format. The default is BAM.</dd> 
<dt><b>-u</b></dt> 
<dd>Do not compress the output. Applies to either BAM or CRAM output format.</dd> 
<dt><b>-1</b></dt> 
<dd>Enable fastest compression level. Only works for BAM or CRAM output.</dd> 
<dt><b>-T </b><i>FILE</i></dt> 
<dd>Provides the padded reference file. Note that without this the @SQ line lengths will be incorrect, so for most use cases this option will be considered as mandatory.</dd> 
<dt><b>-o </b><i>FILE</i></dt> 
<dd>Specifies the output filename. By default output is sent to stdout.</dd> 
<dt><b>--no-PG</b></dt> 
<dd>Do not add a @PG line to the header of the output file.  </dd>
</dl> <h2>AUTHOR</h2>
<p>Written by Heng Li from the Sanger Institute with extensions by Peter Cock from the James Hutton Institute.</p>
 <h2>SEE ALSO</h2>
<p><i><a href="/docs/linux/man/1-samtools/">samtools</a></i>(1)</p>
<p>Samtools website: &lt;http://www.htslib.org/&gt;</p>
