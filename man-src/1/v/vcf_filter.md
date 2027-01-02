---
title: "vcf_filter(1)"
name: "vcf_filter"
section: "1"
letter: "v"
url: "/docs/linux/man/1-vcf_filter/"
description: "vcf_filter – Filter a VCF file"
---

<p>vcf_filter – Filter a VCF file</p> <h2>SYNOPSIS</h2>
<pre><code>vcf_filter [-h] [--no-short-circuit] [--no-filtered] [--output OUTPUT] [--local-script LOCAL_SCRIPT] input filter [filter_args] [filter [filter_args]] ...</code></pre><h2>DESCRIPTION</h2>
<p>This script is part of PyVCF.</p> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>input</dt> 
<dd>File to process (use - for STDIN) (default: None)</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>Show this help message and exit. (default: False)</dd> 
<dt><b>--no-short-circuit</b></dt> 
<dd>Do not stop filter processing on a site if any filter is triggered (default: False)</dd> 
<dt><b>--output</b> OUTPUT</dt> 
<dd>Filename to output [STDOUT] (default: &lt;_io.TextIOWrapper name='&lt;stdout&gt;' mode='w' encoding='ANSI_X3.4-1968'&gt;)</dd> 
<dt><b>--no-filtered</b></dt> 
<dd>Output only sites passing the filters (default: False)</dd> 
<dt><b>--local-script</b> LOCAL_SCRIPT</dt> 
<dd>Python file in current working directory with the filter classes (default: None)</dd>
</dl> <h3>mgq:</h3>
<dl> 
 
<dd>Filters sites with only low quality variants. It is possible to have a high site quality with many low quality calls. This filter demands at least one call be above a threshold quality.</dd>
</dl>
<dl> 
<dt><b>--genotype-quality</b> GENOTYPE_QUALITY</dt> 
<dd>Filter sites with no genotypes above this quality (default: 50)</dd>
</dl> <h3>snp-only:</h3>
<dl> 
 
<dd>Choose only SNP variants</dd>
</dl> <h3>dps:</h3>
<dl> 
 
<dd>Threshold read depth per sample</dd>
</dl>
<dl> 
<dt><b>--depth-per-sample</b> DEPTH_PER_SAMPLE</dt> 
<dd>Minimum required coverage in each sample (default: 5)</dd>
</dl> <h3>avg-dps:</h3>
<dl> 
 
<dd>Threshold average read depth per sample (read_depth / sample_count)</dd>
</dl>
<dl> 
<dt><b>--avg-depth-per-sample</b> AVG_DEPTH_PER_SAMPLE</dt> 
<dd>Minimum required average coverage per sample (default: 3)</dd>
</dl> <h3>eb:</h3>
<dl> 
 
<dd>Filter sites that look like correlated sequencing errors. Some sequencing technologies, notably pyrosequencing, produce mutation hotspots where there is a constant level of noise, producing some reference and some heterozygote calls. This filter computes a Bayes Factor for each site by comparing the binomial likelihood of the observed allelic depths under: * A model with constant error equal to the MAF. * A model where each sample is the ploidy reported by the caller. The test value is the log of the bayes factor. Higher values are more likely to be errors. Note: this filter requires rpy2</dd>
</dl>
<dl> 
<dt><b>--eblr</b> EBLR</dt> 
<dd>Filter sites above this error log odds ratio (default: <b>-10</b>)</dd>
</dl> <h3>sq:</h3>
<dl> 
 
<dd>Filter low quailty sites</dd>
</dl>
<dl> 
<dt><b>--site-quality</b> SITE_QUALITY</dt> 
<dd>Filter sites below this quality (default: 30)</dd>
</dl>
