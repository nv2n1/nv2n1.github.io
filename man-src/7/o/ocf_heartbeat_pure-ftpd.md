---
title: "ocf_heartbeat_pure-ftpd(7)"
name: "ocf_heartbeat_pure-ftpd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_pure-ftpd/"
description: "ocf_heartbeat_Pure-FTPd – Manages a Pure-FTPd FTP server instance"
---

<p>ocf_heartbeat_Pure-FTPd – Manages a Pure-FTPd FTP server instance</p> <h2>SYNOPSIS</h2>
<pre><code>Pure-FTPd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script manages Pure-FTPd in an Active-Passive setup</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>script</b></p>
<p>The full path to the Pure-FTPd startup script. For example, &quot;/sbin/pure-config.pl&quot;</p><p>(unique, optional, string, default &quot;/sbin/pure-config.pl&quot;)</p> <p><b>conffile</b></p>
<p>The Pure-FTPd configuration file name with full path. For example, &quot;/etc/pure-ftpd/pure-ftpd.conf&quot;</p><p>(unique, optional, string, default &quot;/etc/pure-ftpd/pure-ftpd.conf&quot;)</p> <p><b>daemon_type</b></p>
<p>The Pure-FTPd daemon to be called by pure-ftpd-wrapper. Valid options are &quot;&quot; for pure-ftpd, &quot;mysql&quot; for pure-ftpd-mysql, &quot;postgresql&quot; for pure-ftpd-postgresql and &quot;ldap&quot; for pure-ftpd-ldap</p><p>(unique, optional, string, no default)</p> <p><b>pidfile</b></p>
<p>PID file</p><p>(optional, string, default &quot;/run/resource-agents/pure-ftpd-RESOURCE_ID.pid&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Pure-FTPd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Pure-FTPd ocf:heartbeat:Pure-FTPd \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Pure-FTPd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Pure-FTPd ocf:heartbeat:Pure-FTPd \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
