---
title: "vcf-stats(1)"
name: "vcf-stats"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-stats/"
description: "vcf-stats – statistic of VCF file"
---

<p>vcf-stats – statistic of VCF file</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-stats [OPTIONS] file.vcf.gz</code></pre><h2>OPTIONS</h2>
<dl> 
<dt><b>-d</b>, <b>--dump</b> &lt;file&gt;</dt> 
<dd>Take an existing dump file and recreate the files (works with <b>-p</b>)</dd> 
<dt><b>-f</b>, <b>--filters</b> &lt;filter1,filter2&gt;</dt> 
<dd>List of filters such as column/field (any value), column/field=bin:max (cluster in bins),column/field=value (exact value)</dd> 
<dt><b>-p</b>, <b>--prefix</b> &lt;dir/string&gt;</dt> 
<dd>Prefix of output files. If slashes are present, directories will be created.</dd> 
<dt><b>-s</b>, <b>--samples</b> &lt;list&gt;</dt> 
<dd>Process only the listed samples, - for none. Excluding unwanted samples may increase performance considerably.</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd># Calculate stats separately for the filter field, quality and non-indels vcf-stats file.vcf.gz <b>-f</b> FILTER,QUAL=10:200,INFO/INDEL=False <b>-p</b> out/</dd> 
 
<dd># Calculate stats for all samples vcf-stats file.vcf.gz <b>-f</b> FORMAT/DP=10:200 <b>-p</b> out/</dd> 
 
<dd># Calculate stats only for the sample NA00001 vcf-stats file.vcf.gz <b>-f</b> SAMPLE/NA00001/DP=1:200 <b>-p</b> out/</dd> 
 
<dd>vcf-stats file.vcf.gz &gt; perl.dump</dd>
</dl>
