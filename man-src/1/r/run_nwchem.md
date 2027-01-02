---
title: "run_nwchem(1)"
name: "run_nwchem"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run_nwchem/"
description: "run_nwchem – manage nwchem jobs"
---

<p>run_nwchem – manage nwchem jobs</p> <h2>DESCRIPTION</h2>
<p>usage: run_nwchem [-h] [-c [COMMAND]] [-s [SCRATCH]] [-i [INFILE]]</p>
<dl> 
 
<dd>[-o [OUTFILE]] [-z]</dd>
</dl>
<p>run_nwchem is a master script to perform various kinds of Nwchem runs.</p> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> [COMMAND], <b>--command</b> [COMMAND]</dt> 
<dd>Nwchem command. Defaults to nwchem. If you are using mpirun, set this to something like &quot;mpirun nwchem&quot;.</dd> 
<dt><b>-s</b> [SCRATCH], <b>--scratch</b> [SCRATCH]</dt> 
<dd>Scratch directory to perform run in. Specify the root scratch directory as the code will automatically create a temporary subdirectory to run the job.</dd> 
<dt><b>-i</b> [INFILE], <b>--infile</b> [INFILE]</dt> 
<dd>Input filename.</dd> 
<dt><b>-o</b> [OUTFILE], <b>--output</b> [OUTFILE]</dt> 
<dd>Output filename.</dd> 
<dt><b>-z</b>, <b>--gzip</b></dt> 
<dd>Add this option to gzip the final output. Do not gzip if you are going to perform an additional static run.</dd>
</dl>
<p>Author: Shyue Ping Ong</p>
