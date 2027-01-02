---
title: "varcall(1)"
name: "varcall"
section: "1"
letter: "v"
url: "/docs/linux/man/1-varcall/"
description: "varcall – ea-utils: output summry stats or perform variant calling"
---

<p>varcall – ea-utils: output summry stats or perform variant calling</p> <h2>SYNOPSIS</h2>
<pre><code>varcall &lt;-s|-v&gt; &lt;-f REF&gt; [options] bam1 [bam2...]</code></pre><h2>DESCRIPTION</h2>
<p>Version: 0.9.632 (BETA)</p>
<p>Either outputs summry stats for the list of files, or performs variant calling</p>
<p>Options (later options override earlier):</p>
<p><b>-s</b> Calculate statistics <b>-v</b> Calculate variants bases on supplied parameters (see <b>-S</b>) <b>-f</b> Reference fasta (required if using bams, ignored otherwise) <b>-m</b> Min locii depth (0) <b>-a</b> Min allele depth (0) <b>-p</b> Min allele pct by quality (0) <b>-q</b> Min qual (3) <b>-Q</b> Min mapping quality (0) <b>-b</b> Min pct balance (strand/total) (0) <b>-D</b> FLOAT Max duplicate read fraction (depth/length per position) (1) <b>-B</b> Turn off BAQ correction (false) <b>-R</b> Homopolymer repeat indel filtering (8) <b>-e</b> FLOAT Alpha filter to use, requires <b>-l</b> or <b>-S</b> (.05) <b>-g</b> FLOAT Global minimum error rate (default: assume phred is ok) <b>-l</b> INT Number of locii in total pileup used for bonferroni (1 mil) <b>-x</b> CHR:POS Output this pos only, then quit <b>-N</b> FIL Output noise stats to FIL <b>-S</b> FIL Read in statistics and params from a previous run with <b>-s</b> (do this!) <b>-A</b> ANNOT Calculate in-target stats using the annotation file (requires <b>-o</b>) <b>-o</b> PREFIX Output prefix (note: overlaps with <b>-N</b>)</p>
<p>Input files</p>
<p>Files must be sorted bam files with bai index files available. Alternatively, a single pileup file can be supplied.</p>
<p>Output files</p>
<p>Varcalls go to stdout. Stats go to stdout, or stderr if varcalling too</p> <h3>If an output prefix is used, files are created as follows:</h3>
<dl> 
<dt>PREFIX.var</dt> 
<dd>Variant calls in tab delimited 'varcall' format</dd> 
<dt>PREFIX.eav</dt> 
<dd>Variant calls in tab delimited 'ea-var' format</dd> 
<dt>PREFIX.vcf</dt> 
<dd>Variant calls, in vcf format</dd> 
<dt>PREFIX.varsum</dt> 
<dd>Summary of variant calls</dd> 
<dt>PREFIX.tgt</dt> 
<dd>On-target stats detail</dd> 
<dt>PREFIX.tgtsum</dt> 
<dd>Summary of on-target stats</dd> 
<dt>PREFIX.noise</dt> 
<dd>Noise stats detail</dd>
</dl>
<p>Stats Output:</p>
<p>Contains mean, median, quartile information for depth, base quality, read len, mapping quality, indel levels. Also estimates parameters suitable for variant calls, and can be passed directly to this program for variant calls</p>
<p>Filtering Details:</p>
