---
title: "condor_submit_makeflow(1)"
name: "condor_submit_makeflow"
section: "1"
letter: "c"
url: "/docs/linux/man/1-condor_submit_makeflow/"
description: "condor_submit_makeflow – submit workflow to HTCondor batch system"
---

<p><b>condor_submit_makeflow</b> - submit workflow to HTCondor batch system</p>
 <h2>SYNOPSIS</h2>
<pre><code>condor_submit_makeflow [options] &lt;workflow&gt;</code></pre><h2>DESCRIPTION</h2>
<p>condor_submit_makeflow submits Makeflow itself as a batch job, allowing HTCondor to monitor and control the job, so the user does not need to remain logged in while the workflow runs. All options given to condor_submit_makeflow are passed along to the underlying Makeflow.</p>
 <h2>EXIT STATUS</h2>
<p>On success, returns zero. On failure, returns non-zero.</p>
 <h2>EXAMPLE</h2>
<dl> 
 
<dd> <pre>condor_submit_makeflow example.mf
Submitting example.mf as a background job to HTCondor...
Submitting job(s).
1 job(s) submitted to cluster 364.
Makeflow Output : makeflow.364.output
Makeflow Error  : makeflow.364.error
Condor Log      : makeflow.364.condorlog</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>
<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
