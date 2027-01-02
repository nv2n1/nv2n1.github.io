---
title: "macs3_bdgopt(1)"
name: "macs3_bdgopt"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_bdgopt/"
description: "mac3_bdgopt – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_bdgopt – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 bdgopt [-h] <b>-i</b> IFILE [-m {multiply,add,p2q,max,min}]</p>
<dl> 
<dt>[-p [EXTRAPARAM ...]] [--outdir OUTDIR] <b>-o</b> OFILE</dt> 
<dd>[--verbose VERBOSE]</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE</dt> 
<dd>MACS score in bedGraph. Note: this must be a bedGraph file covering the ENTIRE genome. REQUIRED</dd> 
<dt><b>-m</b>, <b>--method</b> {multiply,add,p2q,max,min}</dt> 
<dd>Method to modify the score column of bedGraph file. Available choices are: multiply, add, max, min, or p2q. 1) multiply, the EXTRAPARAM is required and will be multiplied to the score column. If you intend to divide the score column by X, use value of 1/X as EXTRAPARAM. 2) add, the EXTRAPARAM is required and will be added to the score column. If you intend to subtract the score column by X, use value of <b>-X</b> as EXTRAPARAM. 3) max, the EXTRAPARAM is required and will take the maximum value between score and the EXTRAPARAM. 4) min, the EXTRAPARAM is required and will take the minimum value between score and the EXTRAPARAM. 5) p2q, this will convert p-value scores to q-value scores using Benjamini-Hochberg process. The EXTRAPARAM is not required. This method assumes the scores are <b>-log10</b> p-value from MACS3. Any other types of score will cause unexpected errors.</dd> 
<dt><b>-p</b>, <b>--extra-param</b> [EXTRAPARAM ...]</dt> 
<dd>The extra parameter for METHOD. Check the detail of <b>-m</b> option.</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE</dt> 
<dd>Output BEDGraph filename.</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd>
</dl>
