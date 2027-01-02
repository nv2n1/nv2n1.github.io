---
title: "macs3(1)"
name: "macs3"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3/"
description: "macs3 – macs3 - Model-based Analysis for ChIP-Sequencing"
---

<p>macs3 – macs3 - Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 [-h] [--version]</p>
<dl> 
 
<dd>{callpeak,bdgpeakcall,bdgbroadcall,bdgcmp,bdgopt,cmbreps,bdgdiff,filterdup,predictd,pileup,randsample,refinepeak,callvar,hmmratac} ...</dd>
</dl>
<p>macs3 <b>--</b> Model-based Analysis for ChIP-Sequencing</p> <h3>positional arguments:</h3>
<dl> 
 
<dd>{callpeak,bdgpeakcall,bdgbroadcall,bdgcmp,bdgopt,cmbreps,bdgdiff,filterdup,predictd,pileup,randsample,refinepeak,callvar,hmmratac}</dd>
</dl>
<dl> 
<dt>callpeak</dt> 
<dd>Main MACS3 Function: Call peaks from alignment results.</dd> 
<dt>bdgpeakcall</dt> 
<dd>Call peaks from bedGraph file.</dd> 
<dt>bdgbroadcall</dt> 
<dd>Call nested broad peaks from bedGraph file.</dd> 
<dt>bdgcmp</dt> 
<dd>Comparing two signal tracks in bedGraph format.</dd> 
<dt>bdgopt</dt> 
<dd>Operate the score column of bedGraph file.</dd> 
<dt>cmbreps</dt> 
<dd>Combine bedGraph files of scores from replicates.</dd> 
<dt>bdgdiff</dt> 
<dd>Differential peak detection based on paired four bedGraph files.</dd> 
<dt>filterdup</dt> 
<dd>Remove duplicate reads, then save in BED/BEDPE format file.</dd> 
<dt>predictd</dt> 
<dd>Predict d or fragment size from alignment results. In case of PE data, report the average insertion/fragment size from all pairs.</dd> 
<dt>pileup</dt> 
<dd>Pileup aligned reads (single-end) or fragments (paired-end).</dd> 
<dt>randsample</dt> 
<dd>Randomly choose a number/percentage of total reads, then save in BED/BEDPE format file.</dd> 
<dt>refinepeak</dt> 
<dd>Take raw reads alignment, refine peak summits. Inspired by SPP.</dd> 
<dt>callvar</dt> 
<dd>Call variants in given peak regions from the alignment BAM files.</dd> 
<dt>hmmratac</dt> 
<dd>Dedicated peak calling based on Hidden Markov Model for ATAC-seq or scATAC-seq data.</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd>
</dl>
<p>For command line options of each command, type: macs3 COMMAND <b>-h</b></p>
