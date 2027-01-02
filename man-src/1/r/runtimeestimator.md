---
title: "runtimeestimator(1)"
name: "runtimeestimator"
section: "1"
letter: "r"
url: "/docs/linux/man/1-runtimeestimator/"
description: "runtimeestimator – Batch Job Runtime Estimator"
---

<p><code>runtimeestimator</code> – Batch Job Runtime Estimator</p> <h2>SYNOPSIS</h2>
<table> <tr> <td><code>runtimeestimator</code></td> <td>[start_file] [total_runs] [current_run]</td> </tr>
</table><h2>DESCRIPTION</h2>
<p><code>runtimeestimator</code> is a simple program to estimate the total runtime of a batch job consisting of multiple runs. Upon initialisation, it initialises a start file with a time stamp. Each time a run is completed, it prints out the estimated total runtime.</p> <h2>ARGUMENTS</h2>
<p>The following arguments have to be provided:</p>
<dl> 
<dt>start_file</dt> 
<dd>The name of the start file.</dd> 
<dt>total_runs</dt> 
<dd>The total number of runs.</dd> 
<dt>current_run</dt> 
<dd>The current run number that has just been completed.</dd>
</dl> <h2>EXAMPLES</h2>
<p>Some netperfmeter usage examples:</p>
<dl> 
<dt>runtimeestimator runtime.dat 100 0</dt> 
<dd>Initialize runtime estimation (i.e. before the first run). The start file &quot;runtime.dat&quot; is created.</dd> 
<dt>runtimeestimator runtime.dat 100 1</dt> 
<dd>Completed run 1 of 100 (i.e. the first run).</dd> 
<dt>runtimeestimator runtime.dat 100 5</dt> 
<dd>Completed run 5 of 100.</dd> 
<dt>runtimeestimator runtime.dat 100 100</dt> 
<dd>Completed run 100 of 100 (i.e. all runs are complete).</dd>
</dl> <h2>AUTHORS</h2>
<p>Thomas Dreibholz <br/> https://www.nntb.no/~dreibh/netperfmeter <br/> mailto://thomas.dreibholz@gmail.com</p>
