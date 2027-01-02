---
title: "slurm_srst2(1)"
name: "slurm_srst2"
section: "1"
letter: "s"
url: "/docs/linux/man/1-slurm_srst2/"
description: "slurm_srst2 – running srst2 against multiple read sets"
---

<p>slurm_srst2 – running srst2 against multiple read sets</p> <h2>OPTIONS</h2>
<p><b>slurm_srst2</b> [<b>-h</b>] [<b>--walltime</b> WALLTIME] [<b>--memory</b> MEMORY] [<b>--rundir</b> RUNDIR] <b>--script</b> SCRIPT <b>--output</b> OUTPUT [<b>--input_se</b> INPUT_SE [INPUT_SE ...]] [<b>--input_pe</b> INPUT_PE [INPUT_PE ...]] [<b>--forward</b> FORWARD] [<b>--reverse</b> REVERSE] [<b>--other_args</b> OTHER_ARGS]</p> <h2>DESCRIPTION</h2>
<p>Submit SRST2 jobs through SLURM (see srst(1))</p> <h2>OPTIONS</h2>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--walltime</b> WALLTIME</dt> 
<dd>wall time (default 0-1:0 = 1 h)</dd> 
<dt><b>--memory</b> MEMORY</dt> 
<dd>mem (default 4096 = 4gb)</dd> 
<dt><b>--rundir</b> RUNDIR</dt> 
<dd>directory to run in (default current dir)</dd> 
<dt><b>--script</b> SCRIPT</dt> 
<dd>path to srst2 (default srst2)</dd> 
<dt><b>--output</b> OUTPUT</dt> 
<dd>identifier for outputs (will be combined with read set identifiers)</dd> 
<dt><b>--input_se</b> INPUT_SE [INPUT_SE ...]</dt> 
<dd>Single end read file(s) for analysing (may be gzipped)</dd> 
<dt><b>--input_pe</b> INPUT_PE [INPUT_PE ...]</dt> 
<dd>Paired end read files for analysing (may be gzipped)</dd> 
<dt><b>--forward</b> FORWARD</dt> 
<dd>Designator for forward reads (only used if NOT in MiSeq format sample_S1_L001_R1_001.fastq.gz; otherwise default is _1, i.e. expect forward reads as sample_1.fastq.gz)</dd> 
<dt><b>--reverse</b> REVERSE</dt> 
<dd>Designator for reverse reads (only used if NOT in MiSeq format sample_S1_L001_R2_001.fastq.gz; otherwise default is _2, i.e. expect forward reads as sample_2.fastq.gz)</dd> 
<dt><b>--other_args</b> OTHER_ARGS</dt> 
<dd>string containing all other arguments to pass to srst2</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
