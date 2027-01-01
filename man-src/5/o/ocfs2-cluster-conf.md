---
title: "ocfs2.cluster.conf(5)"
name: "ocfs2-cluster-conf"
section: "5"
letter: "o"
url: "/docs/linux/man/5-ocfs2-cluster-conf/"
description: "/etc/ocfs2/cluster.conf – Cluster configuration file for the o2cb cluster stack."
---

<p>/etc/ocfs2/cluster.conf – Cluster configuration file for the <b>o2cb</b> cluster stack.</p> <h2>SYNOPSIS</h2>
<p>The cluster layout of the o2cb cluster stack is specified in /etc/ocfs2/cluster.conf. It lists the name of the cluster, the nodes comprising that cluster and its heartbeat regions. The cluster stack expects this file to be the same on all nodes in that cluster.</p><p>This file should be populated using the o2cb(8) cluster configuration utility. A sample of the same is shown in the example section.</p><h2>DESCRIPTION</h2>
<p>The configuration file is divided into three types of stanzas, each with a list of parameters and values. The three stanza types are <i>cluster</i>, <i>node</i> and <i>heartbeat</i>. While a configuration file can store definitions of multiple clusters, the <b>o2cb</b> cluster stack allows only one cluster to be active at any one time. The name of this active cluster is stored in /etc/sysconfig/o2cb [<b>o2cb.sysconfig(5)</b>].</p>
<p>The <b>cluster stanza</b> specifies the name of the cluster, number of nodes and the heartbeat mode. The cluster name can include up to 16 alphanumeric characters [0-9A-Za-z]. No special characters are allowed.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Parameters</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>node_count</b></td> <td>Number of nodes in the cluster</td> </tr> <tr> <td><b>heartbeat_mode</b></td> <td><b>local</b> or <b>global</b> heartbeat</td> </tr> <tr> <td><b>name</b></td> <td>Cluster name (up to 16 alphanumeric chars [0-9A-Za-z])</td> </tr>
</table>
<p>The <b>node stanza</b> specifies the node name that is part of the cluster alongwith its IPv4 address, port and node number. The node name must match the hostname. The domain name is not required. For example, appserver1.company.com can be appserver1. The IPv4 address need not be the one associated with that hostname. As in, any valid IPv4 address on that node can be used. The <b>o2cb</b> cluster stack will not attempt to match the node name (hostname) with the specified IPv4 address. A low-latency private interconnect address is recommended for best performance.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Parameters</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>ip_port</b></td> <td>IPv4 port</td> </tr> <tr> <td><b>ip_address</b></td> <td>IPv4 address (private interconnect recommended)</td> </tr> <tr> <td><b>number</b></td> <td>Node number (0 - 254)</td> </tr> <tr> <td><b>name</b></td> <td>Node name (<i>hostname</i> without the domain name)</td> </tr> <tr> <td><b>cluster</b></td> <td>Cluster name (should match the name in the cluster stanza)</td> </tr>
</table>
<p>The <b>heartbeat stanza</b> specifies the global heartbeat region UUIDs. A cluster can have up to 32 heartbeat regions. This is an optional stanza and is only required if the global heartbeat mode is enabled. In other words, the regions are only used if <b>heartbeat_mode = global</b> is in the <i>cluster</i> stanza. If not, this stanza is ignored.</p>

<table border="1" style="border-style: solid;"> <tr> <td><b>Parameters</b></td> <td><b>Description</b></td> </tr> <tr> <td><b>region</b></td> <td>Heartbeat region UUID</td> </tr> <tr> <td><b>cluster</b></td> <td>Cluster name (should match the name in the cluster stanza)</td> </tr>
</table>
<p>While manual editing is not recommended, users doing so must follow the format strictly. The stanza should start at the first column and end with a colon. The parameters must start after a tab. A blank line must demarcate each stanza. Care should be taken to avoid stray white-spaces.</p>
 <h2>EXAMPLE</h2>
<p>The example below illustrates populating a cluster.conf with a cluster called webcluster, having 3 nodes and 3 global heartbeat regions, using the <b>o2cb(8)</b> utility.</p>

<pre>$ o2cb add-cluster webcluster
$ o2cb add-node webcluster node7 --ip 192.168.0.107 --number 7
$ o2cb add-node webcluster node6 --ip 192.168.0.106 --number 6
$ o2cb add-node webcluster node10 --ip 192.168.0.110 --number 10
$ o2cb add-heartbeat webcluster /dev/sdg1
$ o2cb add-heartbeat webcluster /dev/sdk1
$ o2cb add-heartbeat webcluster /dev/sdh1
$ o2cb heartbeat-mode webcluster global
$ o2cb list-cluster webcluster
heartbeat:
        region = 77D95EF51C0149D2823674FCC162CF8B
        cluster = webcluster
heartbeat:
        region = DCDA2845177F4D59A0F2DCD8DE507CC3
        cluster = webcluster
heartbeat:
        region = BBA1DBD0F73F449384CE75197D9B7098
        cluster = webcluster
node:
        ip_port = 7777
        ip_address = 192.168.0.107
        number = 7
        name = node7
        cluster = webcluster
node:
        ip_port = 7777
        ip_address = 192.168.0.106
        number = 6
        name = node6
        cluster = webcluster
node:
        ip_port = 7777
        ip_address = 192.168.0.110
        number = 10
        name = node10
        cluster = webcluster
cluster:
        node_count = 3
        heartbeat_mode = global
        name = webcluster
</pre>
 <h2>SEE ALSO</h2>
<p><b><a href="/docs/linux/man/7-o2cb/">o2cb</a>(7)</b> <b>o2cb(8)</b> <b>o2cb.sysconfig(5)</b></p>
 <h2>AUTHORS</h2>
<p>Oracle Corporation</p>
 <h2>COPYRIGHT</h2>
<p>Copyright © 2004, 2012 Oracle. All rights reserved.</p>
