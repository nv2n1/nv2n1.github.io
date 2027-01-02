---
title: "trim_pipeline(1)"
name: "trim_pipeline"
section: "1"
letter: "t"
url: "/docs/linux/man/1-trim_pipeline/"
description: "trim_pipeline – trim pipeline of PALEOMIX suite"
---

<p>trim_pipeline – trim pipeline of PALEOMIX suite</p> <h2>SYNOPSIS</h2>
<pre><code>trim_pipeline [options]</code></pre><h2>DESCRIPTION</h2>
<p>The PALEOMIX pipelines are a set of pipelines and tools designed to aid the rapid processing of High-Throughput Sequencing (HTS) data: The BAM pipeline processes de-multiplexed reads from one or more samples, through sequence processing and alignment, to generate BAM alignment files useful in downstream analyses; the Phylogenetic pipeline carries out genotyping and phylogenetic inference on BAM alignment files, either produced using the BAM pipeline or generated elsewhere; and the Zonkey pipeline carries out a suite of analyses on low coverage equine alignments, in order to detect the presence of F1-hybrids in archaeological assemblages. In addition, PALEOMIX aids in metagenomic analysis of the extracts.</p>
<p>The pipelines have been designed with ancient DNA (aDNA) in mind, and includes several features especially useful for the analyses of ancient samples, but can all be for the processing of modern samples, in order to ensure consistent data processing.</p>
<p><b>trim_pipeline</b> is the trim pipeline of paleomix(1).</p> <h2>OPTIONS</h2>
<dl> 
<dt>trim_pipeline help</dt> 
<dd>Display this message</dd> 
<dt>trim_pipeline example [...]</dt> 
<dd>Create example project in folder.</dd> 
<dt>trim_pipeline makefile [...]</dt> 
<dd>Print makefile template.</dd> 
<dt>trim_pipeline dryrun [...]</dt> 
<dd>Perform dry run of pipeline on provided makefiles. Equivalent to 'bam_pipeline run <b>--dry-run</b> [...]'.</dd> 
<dt>trim_pipeline run [...]</dt> 
<dd>Run pipeline on provided makefiles.</dd> 
<dt>trim_pipeline remap [...]</dt> 
<dd>Re-map hits from previous alignment.</dd>
</dl> <h2>SEE ALSO</h2>
<p>paleomix(1)</p> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
