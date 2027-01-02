---
title: "sga(1)"
name: "sga"
section: "1"
letter: "s"
url: "/docs/linux/man/1-sga/"
description: "sga – String Graph Assembler: de novo genome assembler that uses string graphs"
---

<p>sga – String Graph Assembler: de novo genome assembler that uses string graphs</p> <h2>SYNOPSIS</h2>
<pre><code>sga &lt;command&gt; [options]</code></pre><h2>DESCRIPTION</h2>
<p>Program: sga Version: 0.10.15 Contact: Jared Simpson [js18@sanger.ac.uk]</p> <h3>Commands:</h3>
<dl> 
<dt>preprocess</dt> 
<dd>filter and quality-trim reads</dd> 
<dt>index</dt> 
<dd>build the BWT and FM-index for a set of reads</dd> 
<dt>merge</dt> 
<dd>merge multiple BWT/FM-index files into a single index</dd> 
<dt>bwt2fa</dt> 
<dd>transform a bwt back into a set of sequences</dd> 
<dt>correct</dt> 
<dd>correct sequencing errors in a set of reads</dd> 
<dt>fm-merge</dt> 
<dd>merge unambiguously overlapped sequences using the FM-index</dd> 
<dt>overlap</dt> 
<dd>compute overlaps between reads</dd> 
<dt>assemble</dt> 
<dd>generate contigs from an assembly graph</dd> 
<dt>oview</dt> 
<dd>view overlap alignments</dd> 
<dt>subgraph</dt> 
<dd>extract a subgraph from a graph</dd> 
<dt>filter</dt> 
<dd>remove reads from a data set</dd> 
<dt>rmdup</dt> 
<dd>duplicate read removal</dd> 
<dt>gen-ssa</dt> 
<dd>generate a sampled suffix array for the given set of reads</dd> 
<dt>scaffold</dt> 
<dd>generate ordered sets of contigs using distance estimates</dd> 
<dt>scaffold2fasta</dt> 
<dd>convert the output of the scaffold subprogram into a fasta file</dd> 
<dt>gapfill</dt> 
<dd>fill intra-scaffold gaps</dd>
</dl> <h3>Variant Calling Commands:</h3>
<dl> 
<dt>graph-diff</dt> 
<dd>compare reads to find sequence variants</dd> 
<dt>graph-concordance</dt> 
<dd>check called variants for representation in the assembly graph</dd> 
<dt>rewrite-evidence-bam</dt> 
<dd>fill in sequence and quality information for a variant evidence BAM</dd> 
<dt>haplotype-filter</dt> 
<dd>filter out low-quality haplotypes</dd> 
<dt>somatic-variant-filters</dt> 
<dd>filter out low-quality variants</dd>
</dl> <h3>Experimental commands:</h3>
<dl> 
<dt>preqc</dt> 
<dd>perform pre-assembly quality checks on a set of reads</dd> 
<dt>stats</dt> 
<dd>print summary statistics about a read set</dd> 
<dt>filterBAM</dt> 
<dd>filter out contaminating mate-pair data in a BAM file</dd> 
<dt>cluster</dt> 
<dd>find clusters of reads belonging to the same connected component in an assembly graph</dd> 
<dt>kmer-count</dt> 
<dd>extract all kmers from a BWT file</dd>
</dl> <h2>REPORTING BUGS</h2>
<p>Report bugs to js18@sanger.ac.uk</p>
