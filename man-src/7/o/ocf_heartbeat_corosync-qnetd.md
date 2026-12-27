---
title: "ocf_heartbeat_corosync-qnetd(7)"
name: "ocf_heartbeat_corosync-qnetd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_corosync-qnetd/"
description: "ocf_heartbeat_corosync-qnetd – Corosync QNet daemon resource agent"
---

<p>ocf_heartbeat_corosync-qnetd – Corosync QNet daemon resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>corosync-qnetd [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF Resource script for corosync-qnetd. It manages a corosync-qnetd instance as a HA resource. It is required to copy nss db directory (usually /etc/corosync/qnetd/nssdb) across all nodes (only once - after database is initialized).</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Location of the corosync-qnetd binary</p><p>(optional, string, default &quot;/usr/bin/corosync-qnetd&quot;)</p> <p><b>qnetd_opts</b></p>
<p>Additional options for corosync-qnetd binary. &quot;-4&quot; for example.</p><p>(optional, string, no default)</p> <p><b>qnetd_tool_binary</b></p>
<p>The absolute path to the corosync-qnetd-tool for monitoring with OCF_CHECK_LEVEL greater zero.</p><p>(optional, string, default &quot;/usr/bin/corosync-qnetd-tool&quot;)</p> <p><b>ip</b></p>
<p>IP address to listen on. By default the daemon listens on all addresses (wildcard).</p><p>(optional, string, no default)</p> <p><b>port</b></p>
<p>TCP port to listen on. Default port is 5403.</p><p>(optional, string, no default)</p> <p><b>nss_db_dir</b></p>
<p>Location of the corosync-qnetd nss db directory (empty for default - usually /etc/corosync/qnetd/nssdb)</p><p>(optional, string, no default)</p> <p><b>pid</b></p>
<p>Location of the corosync-qnetd pid/lock</p><p>(optional, string, default &quot;/var/run/corosync-qnetd/corosync-qnetd-RESOURCE_ID.pid&quot;)</p> <p><b>ipc_sock</b></p>
<p>Location of the corosync-qnetd ipc socket</p><p>(optional, string, default &quot;/var/run/corosync-qnetd/corosync-qnetd-RESOURCE_ID.sock&quot;)</p> <p><b>user</b></p>
<p>User running corosync-qnetd</p><p>(optional, string, default &quot;coroqnetd&quot;)</p> <p><b>group</b></p>
<p>Group running corosync-qnetd</p><p>(optional, string, default &quot;coroqnetd&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a corosync-qnetd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_corosync-qnetd ocf:heartbeat:corosync-qnetd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; start-delay=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a corosync-qnetd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_corosync-qnetd ocf:heartbeat:corosync-qnetd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; start-delay=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
