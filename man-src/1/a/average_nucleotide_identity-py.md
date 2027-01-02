---
title: "average_nucleotide_identity.py(1)"
name: "average_nucleotide_identity-py"
section: "1"
letter: "a"
url: "/docs/linux/man/1-average_nucleotide_identity-py/"
description: "average_nucleotide_identity.py – average nucleotide identity"
---

<p>average_nucleotide_identity.py – average nucleotide identity</p> <h2>DESCRIPTION</h2>
<p>usage: average_nucleotide_identity.py [-h] [--version] <b>-o</b> OUTDIRNAME <b>-i</b></p>
<dl> 
<dt>INDIRNAME [-v] [-f] [-s FRAGSIZE]</dt> 
<dd>[-l LOGFILE] [--skip_nucmer] [--skip_blastn] [--noclobber] [--nocompress] [-g] [--gformat GFORMAT] [--gmethod {mpl,seaborn}] [--labels LABELS] [--classes CLASSES] [-m {ANIm,ANIb,ANIblastall,TETRA}] [--scheduler {multiprocessing,SGE}] [--workers WORKERS] [--SGEgroupsize SGEGROUPSIZE] [--SGEargs SGEARGS] [--maxmatch] [--nucmer_exe NUCMER_EXE] [--filter_exe FILTER_EXE] [--blastn_exe BLASTN_EXE] [--makeblastdb_exe MAKEBLASTDB_EXE] [--blastall_exe BLASTALL_EXE] [--formatdb_exe FORMATDB_EXE] [--write_excel] [--rerender] [--subsample SUBSAMPLE] [--seed SEED] [--jobprefix JOBPREFIX]</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>--version</b></dt> 
<dd>show program's version number and exit</dd> 
<dt><b>-o</b> OUTDIRNAME, <b>--outdir</b> OUTDIRNAME</dt> 
<dd>Output directory (required)</dd> 
<dt><b>-i</b> INDIRNAME, <b>--indir</b> INDIRNAME</dt> 
<dd>Input directory name (required)</dd> 
<dt><b>-v</b>, <b>--verbose</b></dt> 
<dd>Give verbose output</dd> 
<dt><b>-f</b>, <b>--force</b></dt> 
<dd>Force file overwriting</dd> 
<dt><b>-s</b> FRAGSIZE, <b>--fragsize</b> FRAGSIZE</dt> 
<dd>Sequence fragment size for ANIb (default 1020)</dd> 
<dt><b>-l</b> LOGFILE, <b>--logfile</b> LOGFILE</dt> 
<dd>Logfile location</dd> 
<dt><b>--skip_nucmer</b></dt> 
<dd>Skip NUCmer runs, for testing (e.g. if output already present)</dd> 
<dt><b>--skip_blastn</b></dt> 
<dd>Skip BLASTN runs, for testing (e.g. if output already present)</dd> 
<dt><b>--noclobber</b></dt> 
<dd>Don't nuke existing files</dd> 
<dt><b>--nocompress</b></dt> 
<dd>Don't compress/delete the comparison output</dd> 
<dt><b>-g</b>, <b>--graphics</b></dt> 
<dd>Generate heatmap of ANI</dd> 
<dt><b>--gformat</b> GFORMAT</dt> 
<dd>Graphics output format(s) [pdf|png|jpg|svg] (default pdf,png,eps meaning three file formats)</dd> 
<dt><b>--gmethod</b> {mpl,seaborn}</dt> 
<dd>Graphics output method (default mpl)</dd> 
<dt><b>--labels</b> LABELS</dt> 
<dd>Path to file containing sequence labels</dd> 
<dt><b>--classes</b> CLASSES</dt> 
<dd>Path to file containing sequence classes</dd> 
<dt><b>-m</b> {ANIm,ANIb,ANIblastall,TETRA}, <b>--method</b> {ANIm,ANIb,ANIblastall,TETRA}</dt> 
<dd>ANI method (default ANIm)</dd> 
<dt><b>--scheduler</b> {multiprocessing,SGE}</dt> 
<dd>Job scheduler (default multiprocessing, i.e. locally)</dd> 
<dt><b>--workers</b> WORKERS</dt> 
<dd>Number of worker processes for multiprocessing (default zero, meaning use all available cores)</dd> 
<dt><b>--SGEgroupsize</b> SGEGROUPSIZE</dt> 
<dd>Number of jobs to place in an SGE array group (default 10000)</dd> 
<dt><b>--SGEargs</b> SGEARGS</dt> 
<dd>Additional arguments for qsub</dd> 
<dt><b>--maxmatch</b></dt> 
<dd>Override MUMmer to allow all NUCmer matches</dd> 
<dt><b>--nucmer_exe</b> NUCMER_EXE</dt> 
<dd>Path to NUCmer executable</dd> 
<dt><b>--filter_exe</b> FILTER_EXE</dt> 
<dd>Path to delta-filter executable</dd> 
<dt><b>--blastn_exe</b> BLASTN_EXE</dt> 
<dd>Path to BLASTN+ executable</dd> 
<dt><b>--makeblastdb_exe</b> MAKEBLASTDB_EXE</dt> 
<dd>Path to BLAST+ makeblastdb executable</dd> 
<dt><b>--blastall_exe</b> BLASTALL_EXE</dt> 
<dd>Path to BLASTALL executable</dd> 
<dt><b>--formatdb_exe</b> FORMATDB_EXE</dt> 
<dd>Path to BLAST formatdb executable</dd> 
<dt><b>--write_excel</b></dt> 
<dd>Write Excel format output tables</dd> 
<dt><b>--rerender</b></dt> 
<dd>Rerender graphics output without recalculation</dd> 
<dt><b>--subsample</b> SUBSAMPLE</dt> 
<dd>Subsample a percentage [0-1] or specific number (1-n) of input sequences</dd> 
<dt><b>--seed</b> SEED</dt> 
<dd>Set random seed for reproducible subsampling.</dd> 
<dt><b>--jobprefix</b> JOBPREFIX</dt> 
<dd>Prefix for SGE jobs (default ANI).</dd>
</dl> <h2>AUTHOR</h2><p> This manpage was written by Nilesh Patra for the Debian distribution and <br/> can be used for any other usage of the program.</p>
