---
title: "helpers.conf(5)"
name: "helpers-conf"
section: "5"
letter: "h"
url: "/docs/linux/man/5-helpers-conf/"
description: "helpers.conf – Slurm configuration file for the helpers plugin."
---

<p>helpers.conf – Slurm configuration file for the helpers plugin.</p>
 <h2>DESCRIPTION</h2>
<p><b>helpers.conf</b> is an ASCII file which defines parameters used by Slurm's &quot;helpers&quot; node feature plugin. The file will always be located in the same directory as the <b>slurm.conf</b>.</p>
 <h2>PARAMETERS</h2>
<p>Parameter names are case insensitive. Any text following a &quot;#&quot; in the configuration file is treated as a comment through the end of that line. The size of each line in the file is limited to 1024 characters. Changes to the configuration file take effect upon restart of Slurm daemons, daemon receipt of the SIGHUP signal, or execution of the command &quot;scontrol reconfigure&quot; unless otherwise noted.</p>

<dl> 
<dt><b>AllowUserBoot</b>=&lt;<i>user1</i>&gt;[,&lt;<i>user2</i>&gt;...]</dt> 
<dd>Controls which users are allowed to change the features with this plugin. Default is to allow ALL users.</dd>
</dl>
<dl> 
<dt><b>BootTime</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Controls how much time a node has to reboot before a timeout occurs and a failure is assumed. Default value is 300 seconds.</dd>
</dl>
<dl> 
<dt><b>ExecTime</b>=&lt;<i>time</i>&gt;</dt> 
<dd>Controls how much time the Helper program can run before a timeout occurs and a failure is assumed. Default value is 10 seconds.</dd>
</dl>
<dl> 
<dt><b>Feature</b>=&lt;<i>string</i>&gt; <b>Helper</b>=&lt;<i>file</i>&gt; &lt;<b>Flags</b>=&lt;<i>flags</i>&gt;</dt> 
<dd>Defines <b>Feature(s)</b> and a corresponding <b>Helper</b> program that reports and modifies the status of the feature(s). Multiple <b>Feature</b> entries are allowed, one for each feature and corresponding program/script. A comma separated list of features can also be defined for one <b>Helper</b>. <p>Features can be defined per node by creating a unique file for each node. The controller must have a <b>helpers.conf</b> that lists all possible helper features.</p>  </dd>
</dl> <dl> 
<dt>Currently supported flags are:</dt> 

</dl>
<dl> 
<dt><b>rebootless</b></dt> 
<dd>Indicate that the feature doesn't require a node reboot. If set, feature activation won't execute the <i>RebootProgram</i>, the node will just register that the node rebooted to slurmctld without an actual reboot.</dd>
<dd> <p>A single <b>helpers.conf</b> can be created that defines features for specific nodes by prepending <i>NodeName=&lt;nodelist&gt;</i> to the front of the <b>Feature</b> line. A <b>Feature</b> not prepended with <i>NodeName</i> will apply to all nodes.</p>  </dd> 
 
<dd> <pre># helpers.conf
NodeName=n1_[1-10] Feature=a1,a2 Helper=/path/helper.sh
NodeName=n2_[1-10] Feature=b1,b2 Helper=/path/helper.sh
Feature=c1,c2 Helper=/path/helper.sh</pre> <p>If a feature is defined in the <b>helpers.conf</b> and is not defined on a specific node in the <b>helpers.conf</b> but is defined for that node in the slurm.conf, that feature is treated as a changeable/rebootable feature by the controller. For example, if feature <i>fa</i> is defined on node <i>node1</i> in the <b>slurm.conf</b> but is only listed on <i>node2</i> in the <b>helpers.conf</b>, the feature will still trigger the node to be rebooted if not active.</p> <p>The <b>Helper</b> is an arbitrary program or script that reports and modifies the feature set on a given node. The helpers are site-specific and are not included with Slurm. Features modified by the helpers require a reboot of the node using the <b>RebootProgram</b>. The <b>Helper</b> program/script must be executable by the <b>SlurmdUser</b>. The same program/script can be used to control multiple features. slurmd will execute the <b>Helper</b> in one of two ways:</p> </dd></dl> <p>1. Execute with no arguments to query the status of node features. It must return an exit code of 0 and either print a superset of the features expected by Slurm, or it can print nothing. Otherwise, the node will be drained.</p>
<p>2. Execute with a single argument of the feature to be activated on node reboot. In the case of multiple features the script is called multiple times.</p> 
<dl> 
<dt><b>MutuallyExclusive</b>=&lt;<i>feature_list</i>&gt;</dt> 
<dd>Prevents certain features from being specified for the same job. There can be multiple <b>MutuallyExclusive</b> entries, each with their own list of features that are mutually exclusive among themselves (i.e. features on one line are only mutually exclusive with other features on the same line, but not mutually exclusive with features on other lines).</dd>
</dl> <h2>EXAMPLE</h2>
<dl> 
<dt><b>/etc/slurm/slurm.conf</b>:</dt> 
<dd>To enable the helpers plugin, the <b>slurm.conf</b> needs to have the following entry:</dd>
<dd> <pre>NodeFeaturesPlugins=node_features/helpers</pre>  </dd></dl>
<dl> 
<dt><b>/etc/slurm/helpers.conf</b>:</dt> 
<dd>The following example <b>helpers.conf</b> demonstrates that multiple features can use the same Helper script and that there can be multiple lists of features that are mutually exclusive. For example, with the following configuration a job cannot request both &quot;nps1&quot; and &quot;nps2&quot;, nor can it request both &quot;mig=on&quot; and &quot;mig=off&quot;. However, it could request &quot;nps1&quot; and &quot;mig=on&quot; at the same time.</dd>
<dd> <pre># helpers.conf
Feature=nps1,nps2,nps4 Helper=/usr/local/bin/nps
Feature=mig=on Helper=/usr/local/bin/mig
Feature=mig=off Helper=/usr/local/bin/mig
MutuallyExclusive=nps1,nps2,nps4
MutuallyExclusive=mig=on,mig=off
ExecTime=60
BootTime=60
AllowUserBoot=user1,user2</pre>  </dd></dl>
<dl> 
<dt><b>Example Helper script</b>:</dt> 
<dd>Helper scripts need to have the executable bit set and must exist on the nodes, where they will be executed by slurmd. When the helper script is called with no arguments it should return the feature(s) that are currently active for the node, with multiple features being new-line delimited. When the helper script is called with a feature to be enabled for the node, it should configure the node in a way that the specified feature will be enabled when the node reboots. This example script just writes the active feature name to a file but production scripts will probably be more complex.</dd>
<dd> <pre>#!/bin/bash
if [ &quot;$1&quot; = &quot;nps1&quot; ]; then
    echo &quot;$1&quot; &gt; /etc/slurm/feature
elif [ &quot;$1&quot; = &quot;nps2&quot; ]; then
    echo &quot;$1&quot; &gt; /etc/slurm/feature
elif [ &quot;$1&quot; = &quot;nps4&quot; ]; then
    echo &quot;$1&quot; &gt; /etc/slurm/feature
else
    cat /etc/slurm/feature
fi</pre>  </dd></dl> <h2>COPYING</h2>
<p>Copyright (C) 2021 NVIDIA CORPORATION. All rights reserved. <br/> Copyright (C) 2021 SchedMD LLC.</p>
<p>This file is part of Slurm, a resource management program. For details, see &lt;https://slurm.schedmd.com/&gt;.</p>
<p>Slurm is free software; you can redistribute it and/or modify it under the terms of the GNU General Public License as published by the Free Software Foundation; either version 2 of the License, or (at your option) any later version.</p>
<p>Slurm is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the GNU General Public License for more details.</p>
 <h2>SEE ALSO</h2>
<p><b>slurm.conf</b>(5)</p>
