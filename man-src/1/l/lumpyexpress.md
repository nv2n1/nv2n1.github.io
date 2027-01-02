---
title: "lumpyexpress(1)"
name: "lumpyexpress"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lumpyexpress/"
description: "lumpyexpress – Automated breakpoint detection for standard analyses"
---

<p>lumpyexpress – Automated breakpoint detection for standard analyses</p> <h2>SYNOPSIS</h2>
<pre><code>lumpyexpress [options]</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-B</b> FILE</dt> 
<dd>full BAM or CRAM file(s) (comma separated) (required)</dd> 
<dt><b>-S</b> FILE</dt> 
<dd>split reads BAM file(s) (comma separated)</dd> 
<dt><b>-D</b> FILE</dt> 
<dd>discordant reads BAM files(s) (comma separated)</dd> 
<dt><b>-R</b> FILE</dt> 
<dd>indexed reference genome fasta file (recommended for CRAMs)</dd> 
<dt><b>-d</b> FILE</dt> 
<dd>bedpe file of depths (comma separated and prefixed by sample:) e.g sample_x:/path/to/sample_x.bedpe,sample_y:/path/to/sample_y.bedpe</dd> 
<dt><b>-o</b> FILE</dt> 
<dd>output file [fullBam.bam.vcf]</dd> 
<dt><b>-x</b> FILE</dt> 
<dd>BED file to exclude</dd> 
<dt><b>-P</b></dt> 
<dd>output probability curves for each variant</dd> 
<dt><b>-m</b> INT</dt> 
<dd>minimum sample weight for a call [4]</dd>
</dl>
<p><b>-r</b> FLOAT trim threshold [0]</p>
<dl> 
<dt><b>-T</b> DIR</dt> 
<dd>temp directory [./output_prefix.XXXXXXXXXXXX]</dd> 
<dt><b>-k</b></dt> 
<dd>keep temporary files</dd> 
<dt><b>-K</b> FILE</dt> 
<dd>path to lumpyexpress.config file</dd>
<dd>(default: same directory as lumpyexpress)</dd></dl>
<dl> 
<dt><b>-v</b></dt> 
<dd>verbose</dd> 
<dt><b>-h</b></dt> 
<dd>show this message</dd>
</dl>
<p>Error: <b>-B</b> is required</p> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
