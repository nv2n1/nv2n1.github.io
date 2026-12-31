---

title: "cl_status(1)"
name: "cl_status"
section: "1"
letter: "c"
url: "/docs/linux/man/1-cl_status/"
description: "cl_status – Check status of the High-Availability Linux (Linux-HA) subsystem"
---

<p>cl_status – Check status of the High-Availability Linux (Linux-HA) subsystem</p> <h2>SYNOPSIS</h2>
<pre><code>cl_status sub-command options parameters</code></pre><h2>DESCRIPTION</h2>
<p><b>cl_status</b> is used to check the status of the High-Availability Linux subsystem.</p> <h2>SUPPORTED SUB-COMMANDS</h2>
<p><b>hbstatus</b></p>
<p>Indicate if heartbeat is running on the local system.</p><p>With <b>-v</b>, gives more details, similar to:</p>
 <pre>version:        3.0.6 (10e3f2130ea1)
managed by:     pacemaker       (respawn)
ccm membership with quorum
        instance 12
        members 2
                1 bob   (born: 6)
                0 alice (born: 12)
        member of partition
bob     active  (nodetype: normal)
        eth1    dead
        eth0    up
alice   active  (nodetype: normal)
        eth1    dead
        eth0    up
10.43.9.55      ping    (nodetype: ping)
        10.43.9.55      up
	  </pre> <p>Note: it is not a concern if a certain link from some node to itself is reported &quot;dead&quot;. For example &quot;mcast&quot; directives usually don't see their own network packages.</p> <p><b>listnodes</b></p>
<p>List the nodes in the cluster.</p>
<p><b>nodetype</b> ping|normal</p>
<p>List the nodes of the given type.</p>
<p><br/>
<b>Note</b>
<br/>
Ping nodes are obsolete in Pacemaker cluster, having been replaced with the pingd resource agent.</p> <p><b>listhblinks</b> <i>node</i></p>
<p>List the network interfaces used as heartbeat links. <i>node</i> should be specified as listed in the <b>ha.cf</b>(5) file for the cluster.</p>
<p><b>hblinkstatus</b> <i>node</i> <i>link</i></p>
<p>Show the status of a heartbeat link. <i>node</i> should be specified as listed in the <b>ha.cf</b>(5) file for the cluster. <i>link</i> should be as per the output of the listhblinks subcommand.</p>
<p><b>clientstatus</b> <i>node</i> <i>client</i> [<i>timeout</i>]</p>
<p>Show the status of heartbeat clients. <i>node</i> and <i>client</i> should be specified as listed in the <b>ha.cf</b>(5) file for the cluster. Timeout is in milliseconds, the default is 100ms.</p>
<p><b>rscstatus</b></p>
<p>Show the status of cluster resources. Status will be one of: local, foreign, all or none.</p>
<p><br/>
<b>Note</b>
<br/>
This option is deprecated, it is obsolete in Pacemaker clusters.</p> <p><b>parameter</b> <b>-p</b> <i>parameter</i></p>
<p>Retrieve the value of cluster parameters. The parameters may be one of the following: apiauth, auto_failback, baud, debug, debugfile, deadping, deadtime, hbversion, hopfudge, initdead, keepalive, logfacility, logfile, msgfmt, nice_failback, node, normalpoll, stonith, udpport, warntime, watchdog.</p>
<p><br/>
<b>Note</b>
<br/>
Some of these options are deprecated; see <b>ha.cf</b>(5)</p> <h2>OPTIONS</h2>
<p>The following options are supported by heartbeat:</p>
<p><b>-v</b></p>
<p>Report more details. Available with hbstatus, listnodes, and listhblinks.</p>
<p><b>-m</b></p>
<p>Make the output more human readable. The default output should be easier for scripts to parse. Available with all commands.</p>
<p><b>-p</b></p>
<p>List only 'ping' nodes. Available with listnodes sub-command.</p>
<p><br/>
<b>Note</b>
<br/>
Ping nodes are obsolete in Pacemaker cluster, having been replaced with the pingd resource agent.</p> <p><b>-n</b></p>
<p>List only 'normal' nodes. Available with listnodes sub-command.</p> <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/8-heartbeat/">heartbeat</a></b>(8), <b>ha.cf</b>(5), <b>authkeys</b>(5)</p> <h2>AUTHORS</h2>
<p><b>Alan Robertson</b> &lt;alanr@unix.sh&gt;</p>
<p>cl_status</p>
<p><b>Lars Ellenberg</b> &lt;lars.ellenberg@linbit.com&gt;</p>
<p>Heartbeat Maintainer; code fixes; documentation updates</p>
<p><b>Juan Pedro Paredes Caballero</b> &lt;juampe@retemail.es&gt;</p>
<p>man page</p>
<p><b>Simon Horman</b> &lt;horms@verge.net.au&gt;</p>
<p>man page</p>
<p><b>Florian Haas</b> &lt;florian.haas@linbit.com&gt;</p>
<p>man page</p>
