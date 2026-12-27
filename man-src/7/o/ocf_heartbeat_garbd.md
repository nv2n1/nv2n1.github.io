---
title: "ocf_heartbeat_garbd(7)"
name: "ocf_heartbeat_garbd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_garbd/"
description: "ocf_heartbeat_garbd – Manages a galera arbitrator instance"
---

<p>ocf_heartbeat_garbd – Manages a galera arbitrator instance</p> <h2>SYNOPSIS</h2>
<pre><code>garbd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for managing Galera arbitrator.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Location of the Galera arbitrator binary</p><p>(optional, string, default &quot;/usr/sbin/garbd&quot;)</p> <p><b>user</b></p>
<p>User running the garbd process</p><p>(optional, string, default &quot;mysql&quot;)</p> <p><b>group</b></p>
<p>Group running garbd (for logfile permissions)</p><p>(optional, string, default &quot;mysql&quot;)</p> <p><b>log</b></p>
<p>The logfile to be used for garbd.</p><p>(optional, string, default &quot;/var/log/garbd.log&quot;)</p> <p><b>pid</b></p>
<p>The pidfile to be used for garbd.</p><p>(optional, string, default &quot;/var/run/garbd.pid&quot;)</p> <p><b>options</b></p>
<p>Additional parameters which are passed to garbd on startup.</p><p>(optional, string, no default)</p> <p><b>wsrep_cluster_address</b></p>
<p>The galera cluster address. This takes the form of: gcomm://node:port,node:port,node:port</p><p>Unlike Galera servers, port is mandatory for garbd.</p>
<p>(required, string, no default)</p> <p><b>wsrep_cluster_name</b></p>
<p>The group name of the Galera cluster to connect to.</p><p>(required, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 20s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a garbd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_garbd ocf:heartbeat:garbd \
  params \
    wsrep_cluster_address=<i>string</i> \
    wsrep_cluster_name=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;20s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a garbd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_garbd ocf:heartbeat:garbd \
  wsrep_cluster_address=<i>string</i> \
  wsrep_cluster_name=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;20s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
