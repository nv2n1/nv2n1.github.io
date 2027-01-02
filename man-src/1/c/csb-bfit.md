---
title: "csb-bfit(1)"
name: "csb-bfit"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-bfit/"
description: "csb-bfit – models non-rigid displacements in protein ensembles with outlier-tolerant probability distributions"
---

<p>csb-bfit – models non-rigid displacements in protein ensembles with outlier-tolerant probability distributions</p> <h2>DESCRIPTION</h2>
<p>usage: csb-bfit [-h] [-c CHAIN1] [-d CHAIN2] [-s {student,k}] [-a ALIGNMENT]</p>
<dl> 
 
<dd>[-o OUTFILE] [-n NITER] [--em] pdb1 pdb2</dd>
</dl>
<p>Python application for robust structure superposition of two structures. bfit models non-rigid displacements in protein ensembles with outlier-tolerant probability distributions.</p> <h3>positional arguments:</h3>
<dl> 
<dt>pdb1</dt> 
<dd>full path to the first structure</dd> 
<dt>pdb2</dt> 
<dd>full path to the second structure</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> CHAIN1, <b>--chain1</b> CHAIN1</dt> 
<dd>Chain of the first structure (default=A)</dd> 
<dt><b>-d</b> CHAIN2, <b>--chain2</b> CHAIN2</dt> 
<dd>Chain of the second structure (default=A)</dd> 
<dt><b>-s</b> {student,k}, <b>--scalemixture</b> {student,k}</dt> 
<dd>Scale mixture distribution (default=student)</dd> 
<dt><b>-a</b> ALIGNMENT, <b>--alignment</b> ALIGNMENT</dt> 
<dd>Alignment in fasta format defining equivalent positions Assumes that chain1 is the first sequence of the alignment and chain2 the second sequence</dd> 
<dt><b>-o</b> OUTFILE, <b>--outfile</b> OUTFILE</dt> 
<dd>file to which the rotated second structure will be written (default=bfit.pdb)</dd> 
<dt><b>-n</b> NITER, <b>--niter</b> NITER</dt> 
<dd>Number of optimization steps (default=200)</dd> 
<dt><b>--em</b></dt> 
<dd>Use the EM algorithm for optimsation (default=False)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
