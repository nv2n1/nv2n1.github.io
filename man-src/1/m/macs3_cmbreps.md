---
title: "macs3_cmbreps(1)"
name: "macs3_cmbreps"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_cmbreps/"
description: "mac3_cmbreps – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_cmbreps – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 cmbreps [-h] <b>-i</b> IFILE [IFILE ...] [-m {fisher,max,mean}]</p>
<dl> 
 
<dd>[--outdir OUTDIR] <b>-o</b> OFILE [--verbose VERBOSE]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b> IFILE [IFILE ...]</dt> 
<dd>MACS score in bedGraph for each replicate. Require at least 2 files such as '-i A B C D'. REQUIRED</dd> 
<dt><b>-m</b>, <b>--method</b> {fisher,max,mean}</dt> 
<dd>Method to use while combining scores from replicates. 1) fisher: Fisher's combined probability test. It requires scores in ppois form (<b>-log10</b> pvalues) from bdgcmp. Other types of scores for this method may cause cmbreps unexpected errors. 2) max: take the maximum value from replicates for each genomic position. 3) mean: take the average value. Note, except for Fisher's method, max or mean will take scores AS IS which means they won't convert scores from log scale to linear scale or vice versa.</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE</dt> 
<dd>Output BEDGraph filename for combined scores.</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd>
</dl>
