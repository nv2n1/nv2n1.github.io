---
title: "macs3_bdgpeakcall(1)"
name: "macs3_bdgpeakcall"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_bdgpeakcall/"
description: "mac3_bdgpeakcall – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_bdgpeakcall – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 bdgpeakcall [-h] <b>-i</b> IFILE [-c CUTOFF] [-l MINLEN] [-g MAXGAP]</p>
<dl> 
<dt>[--cutoff-analysis]</dt> 
<dd>[--cutoff-analysis-max CUTOFF_ANALYSIS_MAX] [--cutoff-analysis-steps CUTOFF_ANALYSIS_STEPS] [--no-trackline] [--verbose VERBOSE] [--outdir OUTDIR] (<b>-o</b> OFILE | <b>--o-prefix</b> OPREFIX)</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-i</b>, <b>--ifile</b> IFILE</dt> 
<dd>MACS score in bedGraph. REQUIRED</dd> 
<dt><b>-c</b>, <b>--cutoff</b> CUTOFF</dt> 
<dd>Cutoff depends on which method you used for score track. If the file contains pvalue scores from MACS3, score 5 means pvalue 1e-5. Regions with signals lower than cutoff will not be considerred as enriched regions. DEFAULT: 5</dd> 
<dt><b>-l</b>, <b>--min-length</b> MINLEN</dt> 
<dd>minimum length of peak, better to set it as d value. DEFAULT: 200</dd> 
<dt><b>-g</b>, <b>--max-gap</b> MAXGAP</dt> 
<dd>maximum gap between significant points in a peak, better to set it as tag size. DEFAULT: 30</dd> 
<dt><b>--cutoff-analysis</b></dt> 
<dd>While set, bdgpeakcall will analyze number or total length of peaks that can be called by different cutoff then output a summary table to help user decide a better cutoff. Note, minlen and maxgap may affect the results. DEFAULT: False</dd> 
<dt><b>--cutoff-analysis-max</b> CUTOFF_ANALYSIS_MAX</dt> 
<dd>The maximum cutoff score for performing cutoff analysis. Together with <b>--cutoff-analysis-steps</b>, the resolution in the final report can be controlled. Please check the description in <b>--cutoff-analysissteps</b> for detail. DEFAULT: 100</dd> 
<dt><b>--cutoff-analysis-steps</b> CUTOFF_ANALYSIS_STEPS</dt> 
<dd>Steps for performing cutoff analysis. It will be used to decide which cutoff value should be included in the final report. Larger the value, higher resolution the cutoff analysis can be. The cutoff analysis function will first find the smallest (at least 0) and the largest (controlled by <b>--cutoff-analysis-max</b>) score in the data, then break the range of score into `CUTOFF_ANALYSIS_STEPS` intervals. It will then use each score as cutoff to call peaks and calculate the total number of candidate peaks, the total basepairs of peaks, and the average length of peak in basepair. Please note that the final report ideally should include `CUTOFF_ANALYSIS_STEPS` rows, but in practice, if the cutoff yield zero peak, the row for that value won't be included. DEFAULT: 100</dd> 
<dt><b>--no-trackline</b></dt> 
<dd>Tells MACS not to include trackline with bedGraph files. The trackline is used by UCSC for the options for display.</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE</dt> 
<dd>Output file name. Mutually exclusive with <b>--o-prefix</b>.</dd> 
<dt><b>--o-prefix</b> OPREFIX</dt> 
<dd>Output file prefix. Mutually exclusive with <b>-o</b>/--ofile.</dd>
</dl>
