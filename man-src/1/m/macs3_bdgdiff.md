---
title: "macs3_bdgdiff(1)"
name: "macs3_bdgdiff"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_bdgdiff/"
description: "mac3_bdgdiff – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_bdgdiff – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 bdgdiff [-h] <b>--t1</b> T1BDG <b>--t2</b> T2BDG <b>--c1</b> C1BDG <b>--c2</b> C2BDG</p>
<dl> 
<dt>[-C CUTOFF] [-l MINLEN] [-g MAXGAP] [--d1 DEPTH1]</dt> 
<dd>[--d2 DEPTH2] [--verbose VERBOSE] [--outdir OUTDIR] (<b>--o-prefix</b> OPREFIX | <b>-o</b> OFILE OFILE OFILE)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--t1</b> T1BDG</dt> 
<dd>MACS pileup bedGraph for condition 1. Incompatible with callpeak <b>--SPMR</b> output. REQUIRED</dd> 
<dt><b>--t2</b> T2BDG</dt> 
<dd>MACS pileup bedGraph for condition 2. Incompatible with callpeak <b>--SPMR</b> output. REQUIRED</dd> 
<dt><b>--c1</b> C1BDG</dt> 
<dd>MACS control lambda bedGraph for condition 1. Incompatible with callpeak <b>--SPMR</b> output. REQUIRED</dd> 
<dt><b>--c2</b> C2BDG</dt> 
<dd>MACS control lambda bedGraph for condition 2. Incompatible with callpeak <b>--SPMR</b> output. REQUIRED</dd> 
<dt><b>-C</b>, <b>--cutoff</b> CUTOFF</dt> 
<dd>log10LR cutoff. Regions with signals lower than cutoff will not be considerred as enriched regions. DEFAULT: 3 (likelihood ratio=1000)</dd> 
<dt><b>-l</b>, <b>--min-len</b> MINLEN</dt> 
<dd>Minimum length of differential region. Try bigger value to remove small regions. DEFAULT: 200</dd> 
<dt><b>-g</b>, <b>--max-gap</b> MAXGAP</dt> 
<dd>Maximum gap to merge nearby differential regions. Consider a wider gap for broad marks. Maximum gap should be smaller than minimum length (<b>-g</b>). DEFAULT: 100</dd> 
<dt><b>--d1</b>, <b>--depth1</b> DEPTH1</dt> 
<dd>Sequencing depth (# of non-redundant reads in million) for condition 1. It will be used together with <b>--d2</b>. See description for <b>--d2</b> below for how to assign them. Default: 1</dd> 
<dt><b>--d2</b>, <b>--depth2</b> DEPTH2</dt> 
<dd>Sequencing depth (# of non-redundant reads in million) for condition 2. It will be used together with <b>--d1</b>. DEPTH1 and DEPTH2 will be used to calculate scaling factor for each sample, to down-scale larger sample to the level of smaller one. For example, while comparing 10 million condition 1 and 20 million condition 2, use <b>--d1</b> 10 <b>--d2</b> 20, then pileup value in bedGraph for condition 2 will be divided by 2. Default: 1</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>--o-prefix</b> OPREFIX</dt> 
<dd>Output file prefix. Actual files will be named as PREFIX_cond1.bed, PREFIX_cond2.bed and PREFIX_common.bed. Mutually exclusive with <b>-o</b>/--ofile.</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE OFILE OFILE</dt> 
<dd>Output filenames. Must give three arguments in order: 1. file for unique regions in condition 1; 2. file for unique regions in condition 2; 3. file for common regions in both conditions. Note: mutually exclusive with <b>--o-prefix</b>.</dd>
</dl>
