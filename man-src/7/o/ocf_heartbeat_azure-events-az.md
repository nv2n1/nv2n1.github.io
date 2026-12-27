---
title: "ocf_heartbeat_azure-events-az(7)"
name: "ocf_heartbeat_azure-events-az"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_azure-events-az/"
description: "ocf_heartbeat_azure-events-az – Microsoft Azure Scheduled Events monitoring agent"
---

<p>ocf_heartbeat_azure-events-az – Microsoft Azure Scheduled Events monitoring agent</p> <h2>SYNOPSIS</h2>
<pre><code>azure-events-az [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent implements a monitor for scheduled (maintenance) events for a Microsoft Azure VM.</p>
<p>If any relevant events are found, it moves all Pacemaker resources away from the affected node to allow for a graceful shutdown.</p>
<p>Deployment:</p>
<p>Set property and location constraint: crm configure property node-health-strategy=custom crm configure location loc_azure_health /'!health-.*'/ rule '#health-azure': defined '#uname'</p>
<p>Set #health-azure attribute to 0 (healthy) for every node in the cluster (example of node1 only): crm_attribute --node node1 --name '#health-azure' --update 0 Configure the RA: crm configure primitive health-azure-events ocf:heartbeat:azure-events-az params eventTypes=&quot;Reboot,Redeploy&quot; verbose=false retry_count=3 retry_wait=20 request_timeout=15 op start start-delay=60s op monitor interval=10s meta failure-timeout=120s crm configure clone health-azure-events-cln health-azure-events meta allow-unhealthy-nodes=true</p>
<p>For further information on Microsoft Azure Scheduled Events, please refer to the following documentation: https://docs.microsoft.com/en-us/azure/virtual-machines/linux/scheduled-events</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>eventTypes</b></p>
<p>A comma-separated list of event types that will be handled by this resource agent. (Possible values: Freeze,Reboot,Redeploy)</p><p>(optional, string, default &quot;Reboot,Redeploy&quot;)</p> <p><b>verbose</b></p>
<p>Set to true to enable verbose logging</p><p>(optional, boolean, default false)</p> <p><b>retry_count</b></p>
<p>Set to any number bigger than zero to enable retry count</p><p>(optional, integer, default 3)</p> <p><b>retry_wait</b></p>
<p>Set retry wait time in seconds</p><p>(optional, integer, default 20)</p> <p><b>request_timeout</b></p>
<p>Set request timeout in seconds</p><p>(optional, integer, default 15)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 240s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a azure-events-az resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_azure-events-az ocf:heartbeat:azure-events-az \
  op monitor timeout=&quot;240s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a azure-events-az resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_azure-events-az ocf:heartbeat:azure-events-az \
  op monitor timeout=&quot;240s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
