---
title: "ocf_heartbeat_sybaseASE(7)"
name: "ocf_heartbeat_sybasease"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_sybasease/"
description: "ocf_heartbeat_sybaseASE – Sybase ASE Failover Instance"
---

<p>ocf_heartbeat_sybaseASE – Sybase ASE Failover Instance</p> <h2>SYNOPSIS</h2>
<pre><code>sybaseASE [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Sybase ASE Failover Instance</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>sybase_home</b></p>
<p>The home directory of sybase products</p><p>(optional, string, default &quot;detect&quot;)</p> <p><b>sybase_ase</b></p>
<p>The directory name under sybase_home where ASE products are installed</p><p>(optional, string, default &quot;detect&quot;)</p> <p><b>sybase_ocs</b></p>
<p>The directory name under sybase_home where OCS products are installed, i.e. ASE-15_0</p><p>(optional, string, default &quot;detect&quot;)</p> <p><b>server_name</b></p>
<p>The ASE server name which is configured for the HA service</p><p>(unique, required, string, no default)</p> <p><b>interfaces_file</b></p>
<p>The full path of interfaces file which is used to start/access the ASE server</p><p>(optional, string, default &quot;detect/interfaces&quot;)</p> <p><b>sybase_user</b></p>
<p>The user who can run ASE server</p><p>(optional, string, default &quot;sybase&quot;)</p> <p><b>db_user</b></p>
<p>The database user required to login to isql.</p><p>(required, string, no default)</p> <p><b>db_passwd</b></p>
<p>The database user's password required to login to isql.</p><p>(optional, string, no default)</p> <p><b>logfile</b></p>
<p>Logfile</p><p>(optional, string, default &quot;detect&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 300s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 300s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 100s. Suggested interval: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 100s. Suggested interval: 30s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 100s. Suggested interval: 120s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 100s. Suggested interval: 120s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a sybaseASE resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_sybaseASE ocf:heartbeat:sybaseASE \
  params \
    server_name=<i>string</i> \
    db_user=<i>string</i> \
  op monitor interval=&quot;30s&quot; timeout=&quot;100s&quot; \
  op monitor depth=&quot;10&quot; timeout=&quot;100s&quot; interval=&quot;120s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a sybaseASE resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_sybaseASE ocf:heartbeat:sybaseASE \
  server_name=<i>string</i> \
  db_user=<i>string</i> \
  op monitor interval=&quot;30s&quot; timeout=&quot;100s&quot; \
  op monitor OCF_CHECK_LEVEL=&quot;10&quot; timeout=&quot;100s&quot; interval=&quot;120s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
