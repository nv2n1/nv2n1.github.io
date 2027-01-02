---
title: "macs3_bdgbroadcall(1)"
name: "macs3_bdgbroadcall"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_bdgbroadcall/"
description: "mac3_bdgbroadcall – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_bdgbroadcall – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 bdgbroadcall [-h] <b>-i</b> IFILE [-c CUTOFFPEAK] [-C CUTOFFLINK]</p>
<dl> 
<dt>[-l MINLEN] [-g LVL1MAXGAP] [-G LVL2MAXGAP]</dt> 
<dd>[--no-trackline] [--verbose VERBOSE] [--outdir OUTDIR] (<b>-o</b> OFILE | <b>--o-prefix</b> OPREFIX)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE</dt> 
<dd>MACS score in bedGraph. REQUIRED</dd> 
<dt><b>-c</b>, <b>--cutoff-peak</b> CUTOFFPEAK</dt> 
<dd>Cutoff for peaks depending on which method you used for score track. If the file contains qvalue scores from MACS3, score 2 means qvalue 0.01. Regions with signals lower than cutoff will not be considerred as enriched regions. DEFAULT: 2</dd> 
<dt><b>-C</b>, <b>--cutoff-link</b> CUTOFFLINK</dt> 
<dd>Cutoff for linking regions/low abundance regions depending on which method you used for score track. If the file contains qvalue scores from MACS3, score 1 means qvalue 0.1, and score 0.3 means qvalue 0.5. DEFAULT: 1</dd> 
<dt><b>-l</b>, <b>--min-length</b> MINLEN</dt> 
<dd>minimum length of peak, better to set it as d value. DEFAULT: 200</dd> 
<dt><b>-g</b>, <b>--lvl1-max-gap</b> LVL1MAXGAP</dt> 
<dd>maximum gap between significant peaks, better to set it as tag size. DEFAULT: 30</dd> 
<dt><b>-G</b>, <b>--lvl2-max-gap</b> LVL2MAXGAP</dt> 
<dd>maximum linking between significant peaks, better to set it as 4 times of d value. DEFAULT: 800</dd> 
<dt><b>--no-trackline</b></dt> 
<dd>Tells MACS not to include trackline with bedGraph files. The trackline is required by UCSC.</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE</dt> 
<dd>Output file name. Mutually exclusive with <b>--o-prefix</b>.</dd> 
<dt><b>--o-prefix</b> OPREFIX</dt> 
<dd>Output file prefix. Mutually exclusive with <b>-o</b>/--ofile.</dd>
</dl>
