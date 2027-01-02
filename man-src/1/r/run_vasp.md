---
title: "run_vasp(1)"
name: "run_vasp"
section: "1"
letter: "r"
url: "/docs/linux/man/1-run_vasp/"
description: "run_vasp – manage vasp jobs"
---

<p>run_vasp – manage vasp jobs</p> <h2>DESCRIPTION</h2>
<p>usage: run_vasp [-h] [-c [COMMAND]] [--no_auto_npar] [-z] [-s [SCRATCH]]</p>
<dl> 
 
<dd>[-ks [STATIC_KPOINT]] [-me [MAX_ERRORS]] [-hd HANDLERS [HANDLERS ...]] [-vd VALIDATORS [VALIDATORS ...]] jobs [jobs ...]</dd>
</dl>
<p>run_vasp is a master script to perform various kinds of VASP runs.</p> <h3>positional arguments:</h3>
<dl> 
<dt>jobs</dt> 
<dd>Jobs to execute. Only sequences of relax, quickrelax, static, rampU, full_relax, static_derived, nonscf_derived, optics_derived are supported at the moment. For example, &quot;relax relax static&quot; will run a double relaxation followed by a static run. By default, suffixes are given sequential numbering,but this can be overridden by adding a number to the jobtype, e.g. relax5 relax6 relax7</dd>
</dl> <h3>options:</h3>
<dl> 
<dt><b>-h</b>, <b>--help</b></dt> 
<dd>show this help message and exit</dd> 
<dt><b>-c</b> [COMMAND], <b>--command</b> [COMMAND]</dt> 
<dd>VASP command. Defaults to pvasp. If you are using mpirun, set this to something like 'mpirun pvasp'.</dd> 
<dt><b>--no_auto_npar</b></dt> 
<dd>Set to true to turn off auto_npar. Useful for certain machines and calculations where you want absolute control.</dd> 
<dt><b>-z</b>, <b>--gzip</b></dt> 
<dd>Add this option to gzip the final output. Do not gzip if you are going to perform an additional static run.</dd> 
<dt><b>-s</b> [SCRATCH], <b>--scratch</b> [SCRATCH]</dt> 
<dd>Scratch directory to perform run in. Specify the root scratch directory as the code will automatically create a temporary subdirectory to run the job.</dd> 
<dt><b>-ks</b> [STATIC_KPOINT], <b>--kpoint-static</b> [STATIC_KPOINT]</dt> 
<dd>The multiplier to use for the KPOINTS of a static run (if any). For example, setting this to 2 means that if your original run was done using a k-point grid of 2x3x3, the static run will be done with a k-point grid of 4x6x6. This defaults to 1, i.e., static runs are performed with the same k-point grid as relaxation runs.</dd> 
<dt><b>-me</b> [MAX_ERRORS], <b>--max-errors</b> [MAX_ERRORS]</dt> 
<dd>Maximum number of errors to allow before quitting</dd> 
<dt><b>-hd</b> HANDLERS [HANDLERS ...], <b>--handlers</b> HANDLERS [HANDLERS ...]</dt> 
<dd>The ErrorHandlers to use specified as string class names, with optional arguments specified as a url-like string. For example, VaspErrorHandler?output_filename=myfile.out specifies a VaspErrorHandler with output_name set to myfile.out. Multiple arguments are joined by a comma. E.g., MyHandler?myfile=a,data=1. The arguments are deserialized using yaml.</dd> 
<dt><b>-vd</b> VALIDATORS [VALIDATORS ...], <b>--validators</b> VALIDATORS [VALIDATORS ...]</dt> 
<dd>The Validators to use specified as string class names, with optional arguments specified as a url-like string. For example, VaspErrorHandler?output_filename=myfile.out specifies a VaspErrorHandler with output_name set to myfile.out. Multiple arguments are joined by a comma. E.g., MyHandler?myfile=a,data=1. The arguments are deserialized using yaml.</dd>
</dl>
<p>Author: Shyue Ping Ong</p>
