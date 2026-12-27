---
title: "ocf_heartbeat_vdo-vol(7)"
name: "ocf_heartbeat_vdo-vol"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_vdo-vol/"
description: "ocf_heartbeat_vdo-vol – VDO resource agent"
---

<p>ocf_heartbeat_vdo-vol – VDO resource agent</p> <h2>SYNOPSIS</h2>
<pre><code>vdo-vol [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF Resource script for VDO (Virtual Data Optimizer) volume(s). It manages VDO volume(s) as a HA resource.</p>
<p>The configuration file needs to be synced to all nodes, and the systemd vdo service must be disabled when using this agent.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>Configuration file</p><p>(optional, string, no default)</p> <p><b>volume</b></p>
<p>VDO Volume (leave empty for all)</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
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
<p>The following is an example configuration for a vdo-vol resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_vdo-vol ocf:heartbeat:vdo-vol \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; start-delay=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a vdo-vol resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_vdo-vol ocf:heartbeat:vdo-vol \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; start-delay=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
