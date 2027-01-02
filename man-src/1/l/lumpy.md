---
title: "lumpy(1)"
name: "lumpy"
section: "1"
letter: "l"
url: "/docs/linux/man/1-lumpy/"
description: "lumpy – Automated breakpoint detection for standard analyses"
---

<p>lumpy – Automated breakpoint detection for standard analyses</p> <h2>SYNOPSIS</h2>
<pre><code>lumpy [OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>LUMPY, a novel SV discovery framework that naturally integrates multiple SV signals jointly across multiple samples. LUMPY yields improved sensitivity, especially when SV signal is reduced owing to either low coverage data or low intra-sample variant allele frequency.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-g</b></dt> 
<dd>Genome file (defines chromosome order)</dd> 
<dt><b>-e</b></dt> 
<dd>Show evidence for each call</dd> 
<dt><b>-w</b></dt> 
<dd>File read windows size (default 1000000)</dd> 
<dt><b>-mw</b></dt> 
<dd>minimum weight for a call</dd> 
<dt><b>-msw</b></dt> 
<dd>minimum per-sample weight for a call</dd> 
<dt><b>-tt</b></dt> 
<dd>trim threshold</dd> 
<dt><b>-x</b></dt> 
<dd>exclude file bed file</dd> 
<dt><b>-t</b></dt> 
<dd>temp file prefix, must be to a writeable directory</dd> 
<dt><b>-P</b></dt> 
<dd>output probability curve for each variant</dd> 
<dt><b>-b</b></dt> 
<dd>output BEDPE instead of VCF</dd> 
<dt><b>-sr</b></dt> 
<dd>bam_file:&lt;file name&gt;,</dd>
<dd>id:&lt;sample name&gt;,</dd> 
 
<dd>back_distance:&lt;distance&gt;,</dd> 
 
<dd>min_mapping_threshold:&lt;mapping quality&gt;,</dd> 
 
<dd>weight:&lt;sample weight&gt;,</dd> 
 
<dd>min_clip:&lt;minimum clip length&gt;,</dd> 
 
<dd>read_group:&lt;string&gt;</dd></dl>
<dl> 
<dt><b>-pe</b></dt> 
<dd>bam_file:&lt;file name&gt;,</dd>
<dd>id:&lt;sample name&gt;,</dd> 
 
<dd>histo_file:&lt;file name&gt;,</dd> 
 
<dd>mean:&lt;value&gt;,</dd> 
 
<dd>stdev:&lt;value&gt;,</dd> 
 
<dd>read_length:&lt;length&gt;,</dd> 
 
<dd>min_non_overlap:&lt;length&gt;,</dd> 
 
<dd>discordant_z:&lt;z value&gt;,</dd> 
 
<dd>back_distance:&lt;distance&gt;,</dd> 
 
<dd>min_mapping_threshold:&lt;mapping quality&gt;,</dd> 
 
<dd>weight:&lt;sample weight&gt;,</dd> 
 
<dd>read_group:&lt;string&gt;</dd></dl>
<dl> 
<dt><b>-bedpe</b></dt> 
<dd>bedpe_file:&lt;bedpe file&gt;,</dd>
<dd>id:&lt;sample name&gt;, weight:&lt;sample weight&gt;</dd></dl> <h2>AUTHOR</h2><p> This manpage was written by Andreas Tille for the Debian distribution and <br/> can be used for any other usage of the program.</p>
