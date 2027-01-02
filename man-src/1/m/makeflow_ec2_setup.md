---
title: "makeflow_ec2_setup(1)"
name: "makeflow_ec2_setup"
section: "1"
letter: "m"
url: "/docs/linux/man/1-makeflow_ec2_setup/"
description: "makeflow_ec2_setup – set up Amazon services for running Makeflow"
---

<p><b>makeflow_ec2_setup</b> - set up Amazon services for running Makeflow</p>
 <h2>SYNOPSIS</h2>
<pre><code>makeflow_ec2_setup &lt;config-file&gt; &lt;ami&gt;</code></pre><h2>DESCRIPTION</h2>
<p>Before using makeflow_ec2_setup, make sure that you install the AWS Command Line Interface tools, have the aws command in your PATH, and run aws configure to set up your secret keys and default region.</p>
<p><b>makeflow_ec2_setup</b> prepares Amazon services for running a Makeflow. It creates a virtual private cluster, subnets, key pairs, and other details, and writes these out to a configuration file given by the first argument. The second argument is the Amazon Machine Image (AMI) that will be used by default in the workflow, if not specified for individual jobs.</p>
<p>Once the configuration file is created, you may run makeflow with the -T amazon option and give the name of the created config file with --amazon-config.</p>
<p>When complete, you can clean up the virtual cluster and related items by running makeflow_ec2_cleanup</p>
 <h2>OPTIONS</h2>
<p>None.</p>
 <h2>EXAMPLES</h2>
<dl> 
 
<dd> <pre>makeflow_ec2_setup my.config ami-343a694f
makeflow -T amazon --amazon-config my.config example.makeflow
makeflow_ec2_cleanup my.config</pre> </dd>
</dl> <h2>COPYRIGHT</h2>
<p>The Cooperative Computing Tools are Copyright (C) 2022 The University of Notre Dame. This software is distributed under the GNU General Public License. See the file COPYING for details.</p>
 <h2>SEE ALSO</h2>

<ul> <li><b>Cooperative Computing Tools Documentation</b></li> <li><b>Makeflow User Manual</b></li> <li><b>makeflow(1)</b> <b>makeflow_monitor(1)</b> <b>makeflow_analyze(1)</b> <b>makeflow_viz(1)</b> <b>makeflow_graph_log(1)</b> <b>starch(1)</b> <b>makeflow_ec2_setup(1)</b> <b>makeflow_ec2_cleanup(1)</b>    </li>
</ul>
