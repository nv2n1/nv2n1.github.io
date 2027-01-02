---
title: "maker_wq(1)"
name: "maker_wq"
section: "1"
letter: "m"
url: "/docs/linux/man/1-maker_wq/"
description: "maker_wq – Run the Maker genome annotation tool using Work Queue to harness heterogenous resources"
---

<p><b>maker_wq</b> - Run the Maker genome annotation tool using Work Queue to harness heterogenous resources</p>
 <h2>SYNOPSIS</h2>
<pre><code>maker_wq [options] maker_opts maker_bopts maker_exe</code></pre><h2>DESCRIPTION</h2>
<p><b>maker_wq</b> is a manager script to run the Maker genome annotation tool using Work Queue to enable the user to harness the heterogenous power of multiple systems simultaneously. It accepts all of the Maker inputs. The primary difference is that the MPI code has been replaced with Work Queue components.</p>
<p><b>maker_wq</b> expects a maker_wq_worker in the path, and can be used from any working directory. All required input files are specified in the standard Maker control files just as in the standard Maker distribution.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b> -port <i>&lt;port&gt;</i></b></dt> 
<dd>Specify the port on which to create the Work Queue</dd> 
<dt><b> -fa <i>&lt;fast_abort&gt;</i></b></dt> 
<dd>Specify a fast abort multiplier</dd> 
<dt><b> -M <i>&lt;project&gt;</i></b></dt> 
<dd>Specify a project name for utilizing shared workers   </dd>
</dl> <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
  <h2>EXAMPLES</h2>
<p>To run maker_wq, specify the same arguments as standard Maker:</p>
<dl> 
 
<dd> <pre>maker_wq maker_opts.ctl maker_bopts.ctl maker_exe.ctl &gt; output</pre> </dd>
</dl>
<p>This will begin the Maker run. All that is needed now is to submit workers that can be accessed by our manager.</p>
 <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
