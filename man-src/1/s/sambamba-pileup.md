---
title: "sambamba-pileup(1)"
name: "sambamba-pileup"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sambamba-pileup/"
description: "sambamba-mileup – make a pileup"
---

<p><b>sambamba-mileup</b> - make a pileup</p> <h2>SYNOPSIS</h2>
<pre><code>sambamba mpileup OPTIONS &lt;input1.bam&gt; &lt;input2.bam&gt; [...] [--samtools samtools mpileup args] [--bcftools bcftools args]</code></pre><h2>DESCRIPTION</h2>
<p>Parallel version of samtools mpileup in map-reduce fashion. Sambamba splits input BAM files into chunks and feeds them to samtools mpileup and, optionally, bcftools in parallel. The chunks are slightly overlapping so that variant calling should not be impacted by these manipulations. The obtained results from the multiple processes are combined as ordered output. Named pipes are created in TMPDIR.</p>
<p>Sambamba mpileup relies on external tools and acts as a multi-core implementation of samtools + bcftools. Therefore, the following tools should be present in the PATH:</p>
<dl> 
 
<dd> <pre>* samtools
* bcftools (when used)</pre> </dd> 
 

</dl>
<ul> <li>If --samtools is skipped, samtools mpileup is called with default arguments ´samtools´</li> <li>If --bcftools is used without parameters, samtools is called with switch ´-gu´ and bcftools is called as ´bcftools view -Ov´</li> <li>If --bcftools is skipped, bcftools is not called</li>
</ul>
<dl> 
 

</dl> <h2>OPTIONS</h2>
<ul> <li><b>-F</b>, <b>--filter=FILTER</b> set custom filter for alignments</li> <li><b>-L</b>, <b>--regions=FILENAME</b> provide BED file with regions (no need to duplicate it in samtools args); all input files must be indexed</li> <li><b>-o</b>, <b>--output-filename=&lt;STDOUT&gt;</b> specify output filename</li> <li><b>-t</b>, <b>--nthreads=NTHREADS</b> maximum number of threads to use</li> <li><b>-b</b>, <b>--buffer-size=4_000_000</b> chunk size (in bytes)</li>
</ul>
<dl> 
 

</dl>
