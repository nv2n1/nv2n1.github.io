---
title: "macs3_bdgcmp(1)"
name: "macs3_bdgcmp"
section: "1"
letter: "m"
url: "/docs/linux/man/1-macs3_bdgcmp/"
description: "mac3_bdgcmp – Model-based Analysis for ChIP-Sequencing"
---

<p>mac3_bdgcmp – Model-based Analysis for ChIP-Sequencing</p> <h2>DESCRIPTION</h2>
<p>usage: macs3 bdgcmp [-h] <b>-t</b> TFILE <b>-c</b> CFILE [-S SFACTOR] [-p PSEUDOCOUNT]</p>
<dl> 
<dt>[-m {ppois,qpois,subtract,logFE,FE,logLR,slogLR,max} [{ppois,qpois,subtract,logFE,FE,logLR,slogLR,max} ...]]</dt> 
<dd>[--verbose VERBOSE] [--outdir OUTDIR] (<b>--o-prefix</b> OPREFIX | <b>-o</b> OFILE [OFILE ...])</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-t</b>, <b>--tfile</b> TFILE</dt> 
<dd>Treatment bedGraph file, e.g. *_treat_pileup.bdg from MACSv2. REQUIRED</dd> 
<dt><b>-c</b>, <b>--cfile</b> CFILE</dt> 
<dd>Control bedGraph file, e.g. *_control_lambda.bdg from MACSv2. REQUIRED</dd> 
<dt><b>-S</b>, <b>--scaling-factor</b> SFACTOR</dt> 
<dd>Scaling factor for treatment and control track. Keep it as 1.0 or default in most cases. Set it ONLY while you have SPMR output from MACS3 callpeak, and plan to calculate scores as MACS3 callpeak module. If you want to simulate 'callpeak' w/o '--to-large', calculate effective smaller sample size after filtering redudant reads in million (e.g., put 31.415926 if effective reads are 31,415,926) and input it for '-S'; for 'callpeak <b>--to-large</b>', calculate effective reads in larger sample. DEFAULT: 1.0</dd> 
<dt><b>-p</b>, <b>--pseudocount</b> PSEUDOCOUNT</dt> 
<dd>The pseudocount used for calculating logLR, logFE or FE. The count will be applied after normalization of sequencing depth. DEFAULT: 0.0, no pseudocount is applied.</dd> 
<dt><b>-m</b>, <b>--method</b> {ppois,qpois,subtract,logFE,FE,logLR,slogLR,max} [{ppois,qpois,subtract,logFE,FE,logLR,slogLR,max} ...]</dt> 
<dd>Method to use while calculating a score in any bin by comparing treatment value and control value. Available choices are: ppois, qpois, subtract, logFE, FE, logLR, slogLR, and max. They represent Poisson Pvalue (<b>-log10</b>(pvalue) form) using control as lambda and treatment as observation, q-value through a BH process for poisson pvalues, subtraction from treatment, linear scale fold enrichment, log10 fold enrichment(need to set pseudocount), log10 likelihood between ChIP-enriched model and open chromatin model(need to set pseudocount), symmetric log10 likelihood between two ChIP-enrichment models, or maximum value between the two tracks. Default option is ppois.</dd> 
<dt><b>--verbose</b> VERBOSE</dt> 
<dd>Set verbose level of runtime message. 0: only show critical message, 1: show additional warning message, 2: show process information, 3: show debug messages. DEFAULT:2</dd> 
<dt><b>--outdir</b> OUTDIR</dt> 
<dd>If specified all output files will be written to that directory. Default: the current working directory</dd> 
<dt><b>--o-prefix</b> OPREFIX</dt> 
<dd>The PREFIX of output bedGraph file to write scores. If it is given as A, and method is 'ppois', output file will be A_ppois.bdg. Mutually exclusive with <b>-o</b>/--ofile.</dd> 
<dt><b>-o</b>, <b>--ofile</b> OFILE [OFILE ...]</dt> 
<dd>Output filename. Mutually exclusive with <b>--o-prefix</b>. The number and the order of arguments for <b>--ofile</b> must be the same as for <b>-m</b>.</dd>
</dl>
