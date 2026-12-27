---
title: "ocf_heartbeat_storage-mon(7)"
name: "ocf_heartbeat_storage-mon"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_storage-mon/"
description: "ocf_heartbeat_storage-mon – storage I/O health status"
---

<p>ocf_heartbeat_storage-mon – storage I/O health status</p> <h2>SYNOPSIS</h2>
<pre><code>storage-mon [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>System health agent that checks the storage I/O status of the given drives and updates the #health-storage attribute. Usage is highly recommended in combination with the HealthSMART monitoring agent. The agent currently support a maximum of 25 devices per instance.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>state_file</b></p>
<p>Location to store the resource state in.</p><p>(unique, optional, string, default &quot;/run/resource-agents/storage-mon-RESOURCE_ID.state&quot;)</p> <p><b>drives</b></p>
<p>The drive(s) to check as a SPACE separated list. Enter the full path to the device, e.g. &quot;/dev/sda&quot;.</p><p>(unique, required, string, no default)</p> <p><b>io_timeout</b></p>
<p>Specify disk I/O timeout in seconds. Minimum 1, recommended 10 (default).</p><p>(optional, integer, default 10)</p> <p><b>check_interval</b></p>
<p>Specify interval between I/O checks in seconds.(Only supported with the damonize option.)</p><p>(optional, integer, default 30)</p> <p><b>inject_errors</b></p>
<p>Used only for testing! Specify % of I/O errors to simulate drives failures.</p><p>(optional, integer, no default)</p> <p><b>daemonize</b></p>
<p>Specifies to start storage-mon as a daemon and check for devices.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 120s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a storage-mon resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_storage-mon ocf:heartbeat:storage-mon \
  params \
    drives=<i>string</i> \
  op monitor timeout=&quot;120s&quot; interval=&quot;30s&quot; start-delay=&quot;0s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a storage-mon resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_storage-mon ocf:heartbeat:storage-mon \
  drives=<i>string</i> \
  op monitor timeout=&quot;120s&quot; interval=&quot;30s&quot; start-delay=&quot;0s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
