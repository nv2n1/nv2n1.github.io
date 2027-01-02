---
title: "make_bed(1)"
name: "make_bed"
section: "1"
letter: "m"
url: "/docs/linux/man/1-make_bed/"
description: "make_bed.py – find methylation in nanopore reads"
---

<p>make_bed.py – find methylation in nanopore reads</p> <h2>DESCRIPTION</h2>
<p><i>/usr/lib/python3/dist-packages/joblib/_multiprocessing_helpers</i>.py:53: UserWarning: [Errno 13] Permission denied. joblib will operate in serial mode</p>
<dl> 
<dt>warnings.warn('%s.</dt> 
<dd>joblib will operate in serial mode' % (e,))</dd>
</dl>
<p>usage: make_bed.py [-h] [-d MIN_READ_DEPTH] [-t MOD_THRESHOLD] <b>-f</b> MCALLER_FILE</p>
<dl> 
 
<dd>[-p POSITIONS] [--control] [--gff] [--ref REF] [--plot] [--plotsummary] [--plotdir PLOTDIR] [--vo] [-v]</dd>
</dl>
<p>Produce bed file of methylated positions based on mCaller output</p> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-d</b> MIN_READ_DEPTH, <b>--min_read_depth</b> MIN_READ_DEPTH</dt> 
<dd>minimum coverage of position to determine methylation (default = 15)</dd> 
<dt><b>-t</b> MOD_THRESHOLD, <b>--mod_threshold</b> MOD_THRESHOLD</dt> 
<dd>minimum fraction of observations with probability of methylation &gt;=50% at a position to include in report (default = 0.5)</dd> 
<dt><b>-f</b> MCALLER_FILE, <b>--mCaller_file</b> MCALLER_FILE</dt> 
<dd>the output file from mCaller to summarize</dd> 
<dt><b>-p</b> POSITIONS, <b>--positions</b> POSITIONS</dt> 
<dd>~bed file of positions for which to calculate % of methylated reads (chromosome,start,end,strand); ignores other thresholds</dd> 
<dt><b>--control</b></dt> 
<dd>take unmethylated positions as a control for motif detection</dd> 
<dt><b>--gff</b></dt> 
<dd>output PacBio-style gff instead of bed (&quot;identificationQv&quot; score will be average probability of methylation)</dd> 
<dt><b>--ref</b> REF</dt> 
<dd>use reference fasta to output longer contexts surrounding a base, from <b>-20</b> to +20</dd> 
<dt><b>--plot</b></dt> 
<dd>plot currents deviations at the positions included (not recommended for many positions)</dd> 
<dt><b>--plotsummary</b></dt> 
<dd>plot currents deviations summarized across the positions included</dd> 
<dt><b>--plotdir</b> PLOTDIR</dt> 
<dd>output directory for plots, default=mCaller_position_plots</dd> 
<dt><b>--vo</b></dt> 
<dd>verbose output including probabilities for each position</dd> 
<dt><b>-v</b>, <b>--version</b></dt> 
<dd>print version</dd>
</dl>
