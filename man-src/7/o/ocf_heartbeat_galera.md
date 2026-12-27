---
title: "ocf_heartbeat_galera(7)"
name: "ocf_heartbeat_galera"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_galera/"
description: "ocf_heartbeat_galera – Manages a galera instance"
---

<p>ocf_heartbeat_galera – Manages a galera instance</p> <h2>SYNOPSIS</h2>
<pre><code>galera [start | stop | status | monitor | promote | demote | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for managing galera database.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Location of the MySQL server binary</p><p>(optional, string, no default)</p> <p><b>client_binary</b></p>
<p>Location of the MySQL client binary</p><p>(optional, string, no default)</p> <p><b>config</b></p>
<p>Configuration file</p><p>(optional, string, no default)</p> <p><b>datadir</b></p>
<p>Directory containing databases</p><p>(optional, string, no default)</p> <p><b>user</b></p>
<p>User running MySQL daemon</p><p>(optional, string, no default)</p> <p><b>group</b></p>
<p>Group running MySQL daemon (for logfile and directory permissions)</p><p>(optional, string, no default)</p> <p><b>log</b></p>
<p>The logfile to be used for mysqld.</p><p>(optional, string, no default)</p> <p><b>pid</b></p>
<p>The pidfile to be used for mysqld.</p><p>(optional, string, no default)</p> <p><b>socket</b></p>
<p>The socket to be used for mysqld.</p><p>(optional, string, no default)</p> <p><b>enable_creation</b></p>
<p>If the MySQL database does not exist, it will be created</p><p>(optional, boolean, default false)</p> <p><b>additional_parameters</b></p>
<p>Additional parameters which are passed to the mysqld on startup. (e.g. --skip-external-locking or --skip-grant-tables)</p><p>(optional, string, no default)</p> <p><b>wsrep_cluster_address</b></p>
<p>The galera cluster address. This takes the form of: gcomm://node,node,node</p><p>Only nodes present in this node list will be allowed to start a galera instance. The galera node names listed in this address are expected to match valid pacemaker node names. If both names need to differ, you must provide a mapping in option cluster_host_map.</p>
<p>(required, string, no default)</p> <p><b>cluster_host_map</b></p>
<p>A mapping of pacemaker node names to galera node names.</p><p>To be used when both pacemaker and galera names need to differ, (e.g. when galera names map to IP from a specific network interface) This takes the form of: pcmk1:node.1.galera;pcmk2:node.2.galera;pcmk3:node.3.galera</p>
<p>where the galera resource started on node pcmk1 would be named node.1.galera in the wsrep_cluster_address</p>
<p>(optional, string, no default)</p> <p><b>check_user</b></p>
<p>Cluster check user.</p><p>(optional, string, no default)</p> <p><b>check_passwd</b></p>
<p>Cluster check user password. Empty passwords are ignored unless the parameter &quot;check_passwd_use_empty&quot; is set to 1.</p><p>(optional, string, no default)</p> <p><b>check_passwd_use_empty</b></p>
<p>Use an empty &quot;check_passwd&quot; password. If this parameter is set to 1, &quot;check_passwd&quot; will be ignored and an empty password is used when calling the &quot;mysql&quot; client binary.</p><p>(optional, boolean, default 0)</p> <p><b>two_node_mode</b></p>
<p>If running in a 2-node pacemaker cluster, rely on pacemaker quorum to allow automatic recovery even when the other node is unreachable. Use it with caution! (and fencing)</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 20s.</p>
<p><b>monitor (Promoted role)</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>promote</b></p>
<p>Promotes the resource to the Master role. Suggested minimum timeout: 300s.</p>
<p><b>demote</b></p>
<p>Demotes the resource to the Slave role. Suggested minimum timeout: 120s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a galera resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_galera ocf:heartbeat:galera \
  params \
    wsrep_cluster_address=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;20s&quot; \
  op monitor role=&quot;Promoted&quot; depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre>  <pre>ms ms_galera p_galera \
  meta notify=&quot;true&quot; interleave=&quot;true&quot;</pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a galera resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_galera ocf:heartbeat:galera \
  wsrep_cluster_address=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;20s&quot; \
  op monitor role=&quot;Promoted&quot; OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; promotable</pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
