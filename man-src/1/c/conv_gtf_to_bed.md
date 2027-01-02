---
title: "conv_gtf_to_bed(1)"
name: "conv_gtf_to_bed"
section: "1"
letter: "c"
url: "/docs/linux/man/1-conv_gtf_to_bed/"
description: "conv_gtf_to_bed – legacy script for invoking the PALEOMIX command \"gtf_to_bed\""
---

<p>conv_gtf_to_bed – legacy script for invoking the PALEOMIX command &quot;gtf_to_bed&quot;</p> <h2>SYNOPSIS</h2>
<pre><code>paleomix gtf_to_bed [options] in.gtf out_prefix [in.scaffolds]</code></pre><h2>DESCRIPTION</h2>
<p>The PALEOMIX pipelines are a set of pipelines and tools designed to aid the rapid processing of High-Throughput Sequencing (HTS) data: The BAM pipeline processes de-multiplexed reads from one or more samples, through sequence processing and alignment, to generate BAM alignment files useful in downstream analyses; the Phylogenetic pipeline carries out genotyping and phylogenetic inference on BAM alignment files, either produced using the BAM pipeline or generated elsewhere; and the Zonkey pipeline carries out a suite of analyses on low coverage equine alignments, in order to detect the presence of F1-hybrids in archaeological assemblages. In addition, PALEOMIX aids in metagenomic analysis of the extracts.</p>
<p>The pipelines have been designed with ancient DNA (aDNA) in mind, and includes several features especially useful for the analyses of ancient samples, but can all be for the processing of modern samples, in order to ensure consistent data processing.</p>
<p><b>conv_gtf_to_bed</b> is a legacy script for invoking the paleomix(1) command &quot;gtf_to_bed&quot;</p> <h2>OPTIONS</h2> <h3>positional arguments:</h3>
<dl> 
<dt>INPUT.gtf</dt> 
<dd>Input file in GTF format.</dd> 
<dt>OUTPUT_PREFIX</dt> 
<dd>Prefix of output files.</dd> 
<dt>SCAFFOLDS</dt> 
<dd>Mapping of scaffolds to contig positions; e.g. mapping individual Un* scaffolds onto chrUn.</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--keep-all-transcripts</b></dt> 
<dd>Include all transcripts in the output BED files, not just the longest transcript of each gene [default: off]</dd> 
<dt><b>--keep-malformed-proteins</b></dt> 
<dd>Include transcripts of protein-coding in the output, even if the the length of the CDS is not divisible by 3 [default: off]</dd> 
<dt><b>--contig-prefix</b> CONTIG_PREFIX</dt> 
<dd>Add prefix to contig names (e.g. 'chr') [default: no prefix].</dd>
</dl> <h2>SEE ALSO</h2>
<p>paleomix(1)</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
