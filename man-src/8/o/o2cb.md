---
title: "o2cb(8)"
name: "o2cb"
section: "8"
letter: "o"
url: "/docs/linux/man/8-o2cb/"
description: "o2cb – Cluster registration utility for the O2CB cluster stack."
---

<p>o2cb – Cluster registration utility for the <i>O2CB</i> cluster stack.</p> <h2>SYNOPSIS</h2>
<pre><code>o2cb [--config-file=path] [-h|--help] [-v|--verbose] [-V|--version] COMMAND [ARGS]</code></pre><h2>DESCRIPTION</h2>
<p><b>o2cb(8)</b> is used to add, remove and list the information in the <b>O2CB</b> cluster configuration file. This utility is also used to register and unregister the cluster, as well as start and stop global heartbeat.</p>
<p>The default location of the configuration file, /etc/ocfs2/cluster.conf, can be overridden using the --config-file option.</p>
 <h2>OPTIONS</h2>
<dl> 
<dt><b>--config-file</b> <i>config-file</i></dt> 
<dd>Specify a path to the configuration file. If not provided, it will use the default path of /etc/ocfs2/cluster.conf.  </dd> 
<dt><b>-v, --verbose</b></dt> 
<dd>Verbose mode.  </dd> 
<dt><b>-h, --help</b></dt> 
<dd>Help.  </dd> 
<dt><b>-V, --version</b></dt> 
<dd>Show version and exit.  </dd>
</dl> <h2>O2CB COMMANDS</h2>
<dl> 
<dt><b>add-cluster</b> <i>cluster-name</i></dt> 
<dd>Adds a cluster to the configuration file. The <b>O2CB</b> configuration file can hold multiple clusters. However, only one cluster can be active at any time.  </dd> 
<dt><b>remove-cluster</b> <i>cluster-name</i></dt> 
<dd>Removes a cluster from the configuration file. This command removes all the nodes and heartbeat regions assigned to the cluster.  </dd> 
<dt><b>add-node</b> <i>cluster-name</i> <i>node-name</i> [<b>--ip</b> <i>ip-address</i>] [<b>--port</b> <i>port</i>] [<b>--number</b> <i>node-number</i>]</dt> 
<dd>Adds a node to the cluster in the configuration file. It accepts three optional arguments. If not provided, the <i>ip-address</i> defaults to the one assigned to the <i>node-name</i>, <i>port</i> to 7777, and <i>node-number</i> to the lowest unused node number.  </dd> 
<dt><b>remove-node</b> <i>cluster-name</i> <i>node-name</i></dt> 
<dd>Removes a node from the cluster in the configuration file.  </dd> 
<dt><b>add-heartbeat</b> <i>cluster-name</i> [<i>uuid</i>|<i>device</i>]</dt> 
<dd>Adds a heartbeat region to the cluster in the configuration file.  </dd> 
<dt><b>remove-heartbeat</b> <i>cluster-name</i> [<i>uuid</i>|<i>device</i>]</dt> 
<dd>Removes a heartbeat region from the cluster in the configuration file.  </dd> 
<dt><b>heartbeat-mode</b> <i>cluster-name</i> [<b>local</b>|<b>global</b>]</dt> 
<dd>Sets the heartbeat mode for the cluster in the configuration file.  </dd> 
<dt><b>list-clusters</b></dt> 
<dd>Lists all the cluster names in the configuration file.  </dd> 
<dt><b>list-cluster</b> <i>cluster-name</i> <b>--oneline</b></dt> 
<dd>Lists all the nodes and heartbeat regions associated with the cluster in the configuration file.  </dd> 
<dt><b>list-nodes</b> <i>cluster-name</i> <b>--oneline</b></dt> 
<dd>Lists all the nodes associated with the cluster in the configuration file.  </dd> 
<dt><b>list-heartbeats</b> <i>cluster-name</i> <b>--oneline</b></dt> 
<dd>Lists all the heartbeat regions associated with the cluster in the configuration file.  </dd> 
<dt><b>register-cluster</b> <i>cluster-name</i></dt> 
<dd>Registers the cluster listed in the configuration file with configfs. If called when the cluster is already registered, it will update configfs with the current configuration.  </dd> 
<dt><b>unregister-cluster</b> <i>cluster-name</i></dt> 
<dd>Unregisters the cluster from configfs.  </dd> 
<dt><b>start-heartbeat</b> <i>cluster-name</i></dt> 
<dd>Starts global heartbeat on all regions for the cluster as listed in the configuration file. If repeated, it will start heartbeat on new regions and stop on regions since removed. It will silently exit if global heartbeat has not been enabled.  </dd> 
<dt><b>stop-heartbeat</b> <i>cluster-name</i></dt> 
<dd>Stops global heartbeat on all regions for the cluster. It will silently exit if global heartbeat has not been enabled.  </dd> 
<dt><b>cluster-status</b> <i>[cluster-name]</i></dt> 
<dd>Shows whether the given cluster is offline or online. If no cluster is provided, it shows the currently active cluster, if any.  </dd>
</dl> <h2>EXAMPLE</h2>
<p>To create a cluster, mycluster having two nodes, node1 and node2, do:</p>

<pre>$ o2cb add-cluster mycluster
$ o2cb add-node mycluster node1 --ip 10.10.10.1
$ o2cb add-node mycluster node2 --ip 10.10.10.2
</pre>
<p>To specify a global heartbeat device, /dev/sda1, do:</p>

<pre>$ o2cb add-heartbeat mycluster /dev/sda1
</pre>
<p>To enable global heartbeat, do:</p>

<pre>$ o2cb heartbeat-mode mycluster global
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> <b>o2cb.sysconfig(5)</b> <b>ocfs2.cluster.conf(5)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2010, 2012 Oracle. All rights reserved.</p>
