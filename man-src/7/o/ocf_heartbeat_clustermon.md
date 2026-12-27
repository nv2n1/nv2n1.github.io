---
title: "ocf_heartbeat_clustermon(7)"
name: "ocf_heartbeat_clustermon"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_clustermon/"
description: "ocf_heartbeat_ClusterMon – Runs crm_mon in the background, recording the cluster status to an HTML file"
---

<p>ocf_heartbeat_ClusterMon – Runs crm_mon in the background, recording the cluster status to an HTML file</p> <h2>SYNOPSIS</h2>
<pre><code>ClusterMon [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a ClusterMon Resource Agent. It outputs current cluster status to the html.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>user</b></p>
<p>The user we want to run crm_mon as</p><p>(optional, string, default &quot;root&quot;)</p> <p><b>update</b></p>
<p>How frequently should we update the cluster status</p><p>(optional, integer, default 15000)</p> <p><b>extra_options</b></p>
<p>Additional options to pass to crm_mon. Eg. -n -r</p><p>(optional, string, no default)</p> <p><b>pidfile</b></p>
<p>PID file location to ensure only one instance is running</p><p>(unique, optional, string, default &quot;/run/resource-agents/ClusterMon_RESOURCE_ID.pid&quot;)</p> <p><b>htmlfile</b></p>
<p>Location to write HTML output to.</p><p>(unique, optional, string, default &quot;/run/resource-agents/ClusterMon_RESOURCE_ID.html&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ClusterMon resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ClusterMon ocf:heartbeat:ClusterMon \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ClusterMon resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ClusterMon ocf:heartbeat:ClusterMon \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
