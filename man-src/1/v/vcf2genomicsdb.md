---
title: "vcf2genomicsdb(1)"
name: "vcf2genomicsdb"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf2genomicsdb/"
description: "vcf2genomicsdb – VCF data converter for GenomicsDB"
---

<p>vcf2genomicsdb – VCF data converter for GenomicsDB</p> <h2>SYNOPSIS</h2>
<pre><code>vcf2genomicsdb [options] &lt;loader_json_config_file&gt;</code></pre><h2>OPTIONS</h2>
<p><b>--help</b>, <b>-h</b></p>
<p><b>--version</b></p>
<p><b>--progress</b>, <b>-p</b></p>
<dl> 
 
<dd>Show import progress</dd> 
 
<dd>specify minimum amount of time between progress messages with <b>--progress=</b>&lt;interval&gt; or <b>-p</b>&lt;interval&gt; where &lt;interval&gt; is a floating point number. Default units are seconds, explicitly specify seconds, minutes, or hours by appending s, m, or h to the end of the number</dd>
</dl>
<p><b>--tmp-directory</b>, <b>-T</b></p>
<dl> 
 
<dd>Specify temporary directory (stores some temporary files during the import process, default is <i>/tmp</i>)</dd>
</dl>
<p><b>--rank</b>, <b>-r</b></p>
<dl> 
 
<dd>Manually assign MPI rank of process, determines on which partition the process will operate</dd>
</dl>
<p><b>--split-files</b></p>
<dl> 
 
<dd>Split the files specified by the callset mapping JSON file according to the column partitions in the loader JSON</dd> 
 
<dd>resulting files will be placed in the same directory as the originals default behavior is to generate split files only for the partition corresponding to the rank</dd> 
 
<dd>Modifiers to <b>--split-files</b>:</dd> 
 
<dd><b>--split-all-partitions</b> Overrides <b>--split-files</b> default behavior and instead creates split files for all partitions <b>--split-files-results-directory</b> Specify where to place split files, overrides default behavior of placing them in the same directory as originals <b>--split-output-filename</b> Create a split file for one column partition and one VCF</dd> 
 
<dd>e.g. vcf2genomicsdb &lt;loader.json&gt; <b>--rank=</b>&lt;rank&gt; <b>--split-files</b> <b>--split-output-filename=</b>&lt;output_path&gt; &lt;input.vcf.gz&gt;</dd> 
 
<dd><b>--split-callset-mapping-file</b></dd> 
 
<dd>Create callset mapping files containing the paths to the generated split files, one callset per partition</dd>
</dl>
