---
title: "ocf_heartbeat_azure-events(7)"
name: "ocf_heartbeat_azure-events"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_azure-events/"
description: "ocf_heartbeat_azure-events – Microsoft Azure Scheduled Events monitoring agent"
---

<p>ocf_heartbeat_azure-events – Microsoft Azure Scheduled Events monitoring agent</p> <h2>SYNOPSIS</h2>
<pre><code>azure-events [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent implements a monitor for scheduled (maintenance) events for a Microsoft Azure VM.</p>
<p>If any relevant events are found, it moves all Pacemaker resources away from the affected node to allow for a graceful shutdown.</p>
<p>Usage: [OCF_RESKEY_eventTypes=VAL] [OCF_RESKEY_verbose=VAL] azure-events ACTION</p>
<p>action (required): Supported values: monitor, help, meta-data eventTypes (optional): List of event types to be considered relevant by the resource agent (comma-separated). Supported values: Freeze,Reboot,Redeploy Default = Reboot,Redeploy / verbose (optional): If set to true, displays debug info. Default = false</p>
<p>Deployment: crm configure primitive rsc_azure-events ocf:heartbeat:azure-events params eventTypes=Reboot,Redeploy verbose=false op monitor interval=10s crm configure clone cln_azure-events rsc_azure-events</p>
<p>For further information on Microsoft Azure Scheduled Events, please refer to the following documentation: https://docs.microsoft.com/en-us/azure/virtual-machines/linux/scheduled-events</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>eventTypes</b></p>
<p>A comma-separated list of event types that will be handled by this resource agent. (Possible values: Freeze,Reboot,Redeploy)</p><p>(optional, string, default &quot;Reboot,Redeploy&quot;)</p> <p><b>verbose</b></p>
<p>Set to true to enable verbose logging</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a azure-events resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_azure-events ocf:heartbeat:azure-events \
  op monitor timeout=&quot;240s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a azure-events resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_azure-events ocf:heartbeat:azure-events \
  op monitor timeout=&quot;240s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
