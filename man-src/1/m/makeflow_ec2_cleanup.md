---
title: "makeflow_ec2_cleanup(1)"
name: "makeflow_ec2_cleanup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_ec2_cleanup/"
description: "makeflow_ec2_cleanup – clean up Amazon services after running Makeflow"
---

<p><b>makeflow_ec2_cleanup</b> - clean up Amazon services after running Makeflow</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_ec2_cleanup &lt;config-file&gt;</code></pre><h2>DESCRIPTION</h2>
<p>makeflow_ec2_cleanup cleans up the virtual private cluster, subnets, and other details that were created by makeflow_ec2_setup and stored in the config file passed on the command line.</p>
<p>It is possible that cleanup may fail, if the cluster or other elements are still in use, and display a message from AWS. In this case, make sure that you have terminated any workflows running in the cluster and try again. If cleanup still fails, you may need to use the AWS console to view and delete the relevant items listed in the config file.</p>
 <h2>OPTIONS</h2>
<p>None.</p>
 <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>makeflow_ec2_cleanup my.config ami-343a694f
makeflow -T amazon --amazon-config my.config example.makeflow
makeflow_ec2_cleanup my.config</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
