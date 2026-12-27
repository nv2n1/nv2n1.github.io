---
title: "ocf_heartbeat_oraasm(7)"
name: "ocf_heartbeat_oraasm"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_oraasm/"
description: "ocf_heartbeat_oraasm – Oracle ASM resource agent"
---

<p>ocf_heartbeat_oraasm – Oracle ASM resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>oraasm [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF Resource script for Oracle ASM. It uses the ohasd init-script to manage a Oracle ASM Disk Group as a HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>user</b></p>
<p>Oracle Grid user</p><p>(optional, string, default &quot;grid&quot;)</p> <p><b>diskgroup</b></p>
<p>The name of the Oracle Disk Group. If not specified, then the Disk Group along with its home should be listed in /etc/oratab.</p><p>(required, string, no default)</p> <p><b>home</b></p>
<p>The Oracle Grid home directory</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a oraasm resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_oraasm ocf:heartbeat:oraasm \
  params \
    diskgroup=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a oraasm resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_oraasm ocf:heartbeat:oraasm \
  diskgroup=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
