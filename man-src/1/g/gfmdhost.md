---
title: "gfmdhost(1)"
name: "gfmdhost"
section: "1"
letter: "g"
url: "/docs/linux/man/1-gfmdhost/"
description: "gfmdhost – Gfarm metadata server host maintenance command"
---

<p>gfmdhost – Gfarm metadata server host maintenance command</p> <h2>SYNOPSIS</h2>
<p>gfmdhost [-l] [-P path] [-1]</p><p>gfmdhost [-N] [-P path] [-1]</p><p>gfmdhost {-c | -m} [-P path] [-1] [-p port-number] [-C cluster-name] [-t {m | c | s}] {metadata-server-name}</p><p>gfmdhost {-d} [-P path] [-1] {metadata-server-name}</p><h2>DESCRIPTION</h2>
<p><b>gfmdhost</b> is used to display and maintain the information about synchronous and asynchronous replicated metadata servers. <b>gfmdhost</b> has functions which can be selected by -l, -c, -m and -d options. These functions are mutually exclusive, and only one option among them can be specified. If none of them is specified, registered metadata server (gfmd host) names will be listed.</p> <h2>FUNCTIONS</h2>
<p>The functions of <b>gfmdhost</b> command are listed in following.</p>
<p>&lt;none&gt;</p>
<p>If no function is specified, all the registered gfmd hosts are displayed in alphabetical order.</p>
<p><b>-l</b></p>
<p>All registered gfmd hosts are listed with detailed information. They are grouped by the clusters and ordered alphabetically.</p><p>The detailed information is displayed in the following order.</p>
<p><b>Connection State (+|||-|?|x|e|u)</b></p>
<p>&quot;+&quot; means that the gfmd is connected to the master gfmd, and its metadata are synchronized. &quot;|&quot; means that the gfmd is connected to the master gfmd, but its metadata have not been synchronized yet. Note that this may happen even on a synchronous slave gfmd, when the slave is just connecting to the master, or in the middle of metadata transfer even if it has been already synchronized. &quot;-&quot; means that the gfmd is not connected to the master gfmd. &quot;?&quot; means either the gfmd state is unknown because it's just after the connection was established, or the master gfmd is Gfarm-2.5.0, but this gfmdhost command is 2.5.1 or later. &quot;x&quot; means that the connection with master gfmd was established, but automatic synchronization was impossible because of too many metadata changes, thus, manual synchronization via dump and restore of the backend database is necessary. &quot;e&quot; means an error happened, and log file must be checked manually. In the case of &quot;x&quot; or &quot;e&quot;, it may be displayed even when the slave gfmd is down. &quot;u&quot; means that the slave gfmd is connected to the master gfmd, but the state is not supported by this gfmdhost command. This column for the master gfmd is always &quot;+&quot;.</p>
<p><b>Server Type (master|slave)</b></p>
<p>This represents whether the gfmd is master or slave.</p>
<p><b>Replication Type (sync|async|-)</b></p>
<p>&quot;sync&quot; means a synchronous replication. &quot;async&quot; means an asynchronous replication. This column for the master is always &quot;-&quot;.</p>
<p><b>Configration of Master Candidate (c|m|s)</b></p>
<p>&quot;m&quot; means the default master gfmd, &quot;c&quot; means a master candidate that can be selected as a master gfmd, and &quot;s&quot; means a gfmd that is not a master candidate and only works for a slave gfmd.</p>
<p><b>Cluster Name</b></p>
<p>A cluster name where the gfmd belongs to. &quot;(default)&quot; is displayed for the default cluster.</p> <p><b>-N</b></p>
<p>Displays a hostname and port number of the connected metadata server.</p>
<p><b>-c</b></p>
<p>Registers the gfmd host that is specified in the argument. -C, -p, -t can be optionally specified.</p>
<p><b>-m</b></p>
<p>Modifies the gfmd host that is specified in the argument. -C, -p, -t can be optionally specified.</p>
<p><b>-d</b></p>
<p>Deletes the gfmd host that is specified in the argument. The master gfmd cannot be deleted.</p>
<p><b>-?</b></p>
<p>Prints usage.</p> <h2>OPTIONS</h2>
<p><b>-C</b> <i>cluster-name</i></p>
<p>This option specifies a cluster name where the gfmd host belongs to. If it is not specified, the default cluster is assumed. This option is only available with -c or -m option.</p><p>The cluster name means a group of synchronous replicated metadata servers. That is, slave metadata servers in the same cluster with the master metadata server are synchronously replicated servers that can be changed to a master metadata server without any loss of metadata operations. Other metadata servers are asynchronously replicated servers.</p> <p><b>-p</b> <i>port-number</i></p>
<p>This option specifies a port number of the gfmd. If it is not specified, 601 is assumed. This option is only available with -c or -m option.</p>
<p><b>-t</b> {m|c|s}</p>
<p>This option specifies a configuration of master candidate. It is only available with -c or -m option. &quot;m&quot; means the default master, &quot;c&quot; means a master candidate and and &quot;s&quot; means a slave only gfmd. If it is not specified, &quot;c&quot; is assumed. The gfmd configured as the default master cannot be changed to a master candidate or slave-only directly. If the gfmd that is not the default master is changed to the default master by &quot;-t m&quot;, the original default master is changed to a master candidate at the same time.</p>
<p><b>-P</b> <i>path</i></p>
<p>This option specifies a pathname or a Gfarm URL to identify a metadata server which will be accessed by this command. If not specified, &quot;/&quot; is used as the default value.</p>
<p><b>-1</b></p>
<p>With this option, gfmdhost only tries to connect with one metadata server specified by -P option, or if missing, metadb_server_host statement in gfarm2.conf file.</p> <h2>SEE ALSO</h2>
<p><b>gfarm2.conf</b>(5)</p>
