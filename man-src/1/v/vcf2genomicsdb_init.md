---
title: "vcf2genomicsdb_init(1)"
name: "vcf2genomicsdb_init"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf2genomicsdb_init/"
description: "vcf2genomicsdb_init – workspace initializer for GenomicsDB"
---

<p>vcf2genomicsdb_init – workspace initializer for GenomicsDB</p> <h2>SYNOPSIS</h2>
<pre><code>vcf2genomicsdb_init [options]</code></pre><h2>OPTIONS</h2>
<dl> 
 
<dd>--help, -h</dd> 
 
<dd>Print a usage message summarizing options available and exit</dd> 
 
<dd>--workspace=&lt;GenomicsDB workspace URI&gt;, -w &lt;GenomicsDB workspace URI&gt;</dd> 
 
<dd>If workspace does not exist, it is created first exits if workspace exists and is invoked without the overwrite-workspace option</dd> 
 
<dd>--overwrite-workspace, -o</dd> 
 
<dd>Allow for workspace json artifacts to be overwritten</dd> 
 
<dd>--sample-list=&lt;sample list&gt;, -s &lt;sample list file&gt;</dd> 
 
<dd>Specify sample URIs for import, one line per sample path</dd> 
 
<dd>--samples-dir=&lt;folder to samples&gt;, -S &lt;folder to samples&gt;</dd> 
 
<dd>Specify Folder URI containing samples. Only vcf.gz/bcf.gz compressed samples are considered</dd> 
 
<dd>--interval-list=&lt;genomic interval list&gt;, -i &lt;genomic interval list file&gt;</dd> 
 
<dd>Optional, create array partitions from intervals in interval list, one line per interval, default is partition by chromosome/contig, overrides <b>--number-of-array-partitions</b> and <b>--size-of-array-partitions</b></dd> 
 
<dd>--number-of-array-partitions=&lt;number&gt;, -n &lt;number&gt;</dd> 
 
<dd>Optional, suggested number of array partitions. Usually, the partitioning is per contig But, if this is 0, only a single array is created for the entire genomic space and it overrides all other partition specific command arguments</dd> 
 
<dd>--size-of-array-partitions=&lt;size&gt;, -z &lt;size&gt;</dd> 
 
<dd>Optional, suggested size of arrays partitions, overrides <b>--number-of-array-partitions</b></dd> 
 
<dd>--merge-small-contigs, -m</dd> 
 
<dd>Optional, default is false and any contig smaller than ~1M will be merged into scaffolds</dd> 
 
<dd>--include-fields=&lt;fields&gt;, -f &lt;fields&gt;</dd> 
 
<dd>Optional, Include only fields(comma-separated) listed in this argument while generating the vidmap default is to include all fields found in the vcf headers</dd> 
 
<dd>--template-loader-json=&lt;template file&gt;, -t &lt;template file&gt;</dd> 
 
<dd>Optional, specify a template loader json file to use as a basis with loader json files</dd> 
 
<dd>--append-samples, -a</dd> 
 
<dd>Optional, if specified, callsets will be appended with the new samples and lb_row_idx set to the new starting row. Note that the workspace and vidmap/callset/loader jsons should already exist and that the interval list, number and size of partitions and merge small contigs options are ignored with append samples</dd> 
 
<dd>--verbose, -v</dd> 
 
<dd>Allow verbose messages to be logged</dd> 
 
<dd>--version Print version and exit</dd>
</dl>
