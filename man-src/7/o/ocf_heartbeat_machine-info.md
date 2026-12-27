---
title: "ocf_heartbeat_machine-info(7)"
name: "ocf_heartbeat_machine-info"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_machine-info/"
description: "ocf_heartbeat_machine-info – Records various node attributes in the CIB"
---

<p>ocf_heartbeat_machine-info – Records various node attributes in the CIB</p> <h2>SYNOPSIS</h2>
<pre><code>machine-info [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a Virtual Machine and Container Registration Service Resource Agent. It records (in the CIB) attributes about the number of running virtual machines and containers running on the node. It uses systemd machinectl. Sample output: machines: 5</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pidfile</b></p>
<p>PID file</p><p>(optional, string, default &quot;/run/resource-agents/MachineInfo-RESOURCE_ID&quot;)</p> <p><b>delay</b></p>
<p>Interval to allow values to stabilize</p><p>(optional, string, default &quot;0s&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a machine-info resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_machine-info ocf:heartbeat:machine-info \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a machine-info resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_machine-info ocf:heartbeat:machine-info \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
