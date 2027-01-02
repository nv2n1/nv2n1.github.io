---
title: "dirvish-runall(8)"
name: "dirvish-runall"
section: "8"
letter: "d"
url: "/docs/linux/man/8-dirvish-runall/"
description: "dirvish-runall – run a set of dirvish backup jobs."
---

<p>dirvish-runall – run a set of dirvish backup jobs.</p> <h2>SYNOPSIS</h2>
<pre><code>dirvish-runall[OPTIONS]</code></pre><h2>DESCRIPTION</h2>
<p>Run all the jobs specified in the <b>Runall</b> field of the dirvish master configuration file.</p> <h2>OPTIONS</h2>
<p>Each option may be unambiguously abbreviated.</p>
<dl> 
<dt><b>--config</b><i> configfile</i></dt> 
<dd>Read <i>configfile</i> for the <b>Runall:</b> field. By default <b>dirvish-runall</b> will use the <b>Runall:</b> field from the master configuration file. <p>This will only be used by <b>dirvish-runall</b> itself and not be propagated to the <b>dirvish</b> processes.</p> <p>See <b>dirvish.conf(5)</b> for more details.</p> </dd> 
<dt><b>--no-run</b></dt> 
 
<dt><b>--dry-run</b></dt> 
<dd>Don't actually do anything. Just display what would have happened.</dd> 
<dt><b>--quiet</b></dt> 
<dd>Run quietly, only report errors. <p>Normally <b>dirvish-runall</b> will report the dirvish commands invoked with timestamps.</p> </dd> 
<dt><b>--version</b></dt> 
<dd>Print the version information and exit.</dd>
</dl> <h2>EXIT CODES</h2>
<p>To facilitate further automation and integration of <b>dirvish-runall</b> with other tools <b>dirvish-runall</b> provides rationalised exit codes. The exit codes are range based. While the code for a specific error may change from one version to another it will remain within the specified range. So don't test for specific exit codes but instead test for a range of values. To the degree possible higher value ranges indicate more severe errors.</p>
<dl> 
<dt>0</dt> 
<dd>success</dd> 
<dt>1-199</dt> 
<dd>Number of <b>dirvish</b> jobs that failed. If more than 199 jobs failed 199 will be the exit code.</dd> 
<dt>200-219</dt> 
<dd>An error was encountered in loading a configuration file.</dd> 
<dt>220-254</dt> 
<dd>An error was detected in the configuration.</dd> 
<dt>255</dt> 
<dd>Incorrect usage.</dd>
</dl> <h2>FILES</h2>
<dl> 
<dt><b>/etc/dirvish/master.conf</b></dt> 
<dd>alternate master configuration file.</dd> 
<dt><b>/etc/dirvish.conf</b></dt> 
<dd>master configuration file.</dd>
</dl> <h2>SEE ALSO</h2>
<pre>dirvish.conf(5)</pre>
