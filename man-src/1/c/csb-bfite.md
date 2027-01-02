---
title: "csb-bfite(1)"
name: "csb-bfite"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-bfite/"
description: "csb-bfite – models non-rigid displacements in protein ensembles with outlier-tolerant probability distributions"
---

<p>csb-bfite – models non-rigid displacements in protein ensembles with outlier-tolerant probability distributions</p> <h2>DESCRIPTION</h2>
<p>usage: csb-bfite [-h] [-c CHAIN] [-s {student,k}] [-a ALIGNMENT] [-o OUTFILE]</p>
<dl> 
 
<dd>[-n NITER] pdb</dd>
</dl>
<p>Python application for robust structure superposition of an ensemble of structures. bfite models non-rigid displacements in protein ensembles with outlier-tolerant probability distributions.</p> <h3>positional arguments:</h3>
<dl> 
<dt>pdb</dt> 
<dd>full path to the ensemble</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> CHAIN, <b>--chain</b> CHAIN</dt> 
<dd>Chain (default=A)</dd> 
<dt><b>-s</b> {student,k}, <b>--scalemixture</b> {student,k}</dt> 
<dd>Scale mixture distribution (default=student)</dd> 
<dt><b>-a</b> ALIGNMENT, <b>--alignment</b> ALIGNMENT</dt> 
<dd>Alignment in fasta format defining equivalent positions Assumes that chain1 is the first sequence of the alignment and chain2 the second sequence</dd> 
<dt><b>-o</b> OUTFILE, <b>--outfile</b> OUTFILE</dt> 
<dd>file to which the rotated second structure will be written (default=bfit.pdb)</dd> 
<dt><b>-n</b> NITER, <b>--niter</b> NITER</dt> 
<dd>Number of optimization steps (default=200)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
