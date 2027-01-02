---
title: "vcf-isec(1)"
name: "vcf-isec"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf-isec/"
description: "vcf-isec – create intersections, unions, complements on bgzipped and tabix indexed VCF or tab-delimited files"
---

<p>vcf-isec – create intersections, unions, complements on bgzipped and tabix indexed VCF or tab-delimited files</p> <h2>SYNOPSIS</h2>
<pre><code>vcf-isec [OPTIONS] file1.vcf file2.vcf ...</code></pre><h2>DESCRIPTION</h2>
<p>About: Create intersections, unions, complements on bgzipped and tabix indexed VCF or tab-delimited files.</p>
<dl> 
 
<dd>Note that lines from all files can be intermixed together on the output, which can yield unexpected results.</dd>
</dl> <h2>OPTIONS</h2>
<dl> 
<dt><b>-C</b>, <b>--chromosomes</b> &lt;list|file&gt;</dt> 
<dd>Process the given chromosomes (comma-separated list or one chromosome per line in a file).</dd> 
<dt><b>-c</b>, <b>--complement</b></dt> 
<dd>Output positions present in the first file but missing from the other files.</dd> 
<dt><b>-d</b>, <b>--debug</b></dt> 
<dd>Debugging information</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Continue even if the script complains about differing columns.</dd> 
<dt><b>-o</b>, <b>--one-file-only</b></dt> 
<dd>Print only entries from the left-most file. Without <b>-o</b>, all unique positions will be printed.</dd> 
<dt><b>-n</b>, <b>--nfiles</b> [+-=]&lt;int&gt;</dt> 
<dd>Output positions present in this many (=), this many or more (+), or this many or fewer (-) files.</dd> 
<dt><b>-p</b>, <b>--prefix</b> &lt;path&gt;</dt> 
<dd>If present, multiple files will be created with all possible isec combinations. (Suitable for Venn Diagram analysis.)</dd> 
<dt><b>-t</b>, <b>--tab</b> &lt;chr:pos:file&gt;</dt> 
<dd>Tab-delimited file with indexes of chromosome and position columns. (1-based indexes)</dd> 
<dt><b>-w</b>, <b>--win</b> &lt;int&gt;</dt> 
<dd>In repetitive sequences, the same indel can be called at different positions. Consider records this far apart as matching (be it a SNP or an indel).</dd> 
<dt><b>-h</b>, -?, <b>--help</b></dt> 
<dd>This help message.</dd>
</dl> <h2>EXAMPLES</h2>
<dl> 
 
<dd>bgzip file.vcf; tabix <b>-p</b> vcf file.vcf.gz bgzip file.tab; tabix <b>-s</b> 1 <b>-b</b> 2 <b>-e</b> 2 file.tab.gz</dd>
</dl>
