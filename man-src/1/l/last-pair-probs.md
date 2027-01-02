---
title: "last-pair-probs(1)"
name: "last-pair-probs"
section: "1"
letter: "l"
url: "/docs/linux/man/1-last-pair-probs/"
description: "last-pair-probs – Read alignments of paired DNA reads to a genome, and do estimations"
---

<p>last-pair-probs – Read alignments of paired DNA reads to a genome, and do estimations</p> <h2>SYNOPSIS</h2>
<p>last-pair-probs [options] interleaved-alignments</p><p>last-pair-probs [options] alignments1 alignments2</p><h2>DESCRIPTION</h2>
<p>Read alignments of paired DNA reads to a genome, and: (1) estimate the distribution of distances between paired reads, (2) estimate the probability that each alignment represents the genomic source of the read.</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-r</b>, <b>--rna</b></dt> 
<dd>assume the reads are from potentially-spliced RNA</dd> 
<dt><b>-e</b>, <b>--estdist</b></dt> 
<dd>just estimate the distribution of distances</dd> 
<dt><b>-m</b> M, <b>--mismap</b>=<i>M</i></dt> 
<dd>don't write alignments with mismap probability &gt; M (default: 0.01)</dd> 
<dt><b>-f</b> BP, <b>--fraglen</b>=<i>BP</i></dt> 
<dd>mean distance in bp</dd> 
<dt><b>-s</b> BP, <b>--sdev</b>=<i>BP</i></dt> 
<dd>standard deviation of distance</dd> 
<dt><b>-d</b> PROB, <b>--disjoint</b>=<i>PROB</i></dt> 
<dd>prior probability of disjoint mapping (default: 0.02 if <b>-r</b>, else 0.01)</dd> 
<dt><b>-c</b> CHROM, <b>--circular</b>=<i>CHROM</i></dt> 
<dd>specifies that chromosome CHROM is circular (default: chrM)</dd> 
<dt><b>-V</b>, <b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
