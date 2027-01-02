---
title: "csb-precision(1)"
name: "csb-precision"
section: "1"
letter: "c"
url: "/docs/linux/man/1-csb-precision/"
description: "csb-precision – measure the precision and coverage of a fragment library"
---

<p>csb-precision – measure the precision and coverage of a fragment library</p> <h2>DESCRIPTION</h2>
<p>usage: csb-precision [-h] <b>-p</b> PDB <b>-n</b> NATIVE [-c CHAIN] [-t TOP] [-C CPU]</p>
<dl> 
<dt>[-r RMSD] [-o OUTPUT] [-s]</dt> 
<dd>library</dd>
</dl>
<p>Measure the precision and coverage of a fragment library stored in Rosetta NNmake format.</p> <h3>positional arguments:</h3>
<dl> 
<dt>library</dt> 
<dd>Fragment library file in Rosetta NNmake format</dd>
</dl> <h3>optional arguments:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-p</b> PDB, <b>--pdb</b> PDB</dt> 
<dd>the PDB database (a directory containing all PDB files)</dd> 
<dt><b>-n</b> NATIVE, <b>--native</b> NATIVE</dt> 
<dd>native structure of the target (PDB file)</dd> 
<dt><b>-c</b> CHAIN, <b>--chain</b> CHAIN</dt> 
<dd>chain identifier (if not specified, the first chain)</dd> 
<dt><b>-t</b> TOP, <b>--top</b> TOP</dt> 
<dd>read top N fragments per position (default=25)</dd> 
<dt><b>-C</b> CPU, <b>--cpu</b> CPU</dt> 
<dd>maximum degree of parallelism (default=4)</dd> 
<dt><b>-r</b> RMSD, <b>--rmsd</b> RMSD</dt> 
<dd>RMSD cutoff for precision and coverage (default=1.5)</dd> 
<dt><b>-o</b> OUTPUT, <b>--output</b> OUTPUT</dt> 
<dd>output directory (default=.)</dd> 
<dt><b>-s</b>, <b>--save-structures</b></dt> 
<dd>create a PDB file for each fragment, superimposed over the native (default=False)</dd>
</dl> <h2>AUTHOR</h2>
<p>This manpage was written by Andreas Tille for the Debian distribution and can be used for any other usage of the program.</p>
