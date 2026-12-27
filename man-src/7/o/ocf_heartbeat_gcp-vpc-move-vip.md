---
title: "ocf_heartbeat_gcp-vpc-move-vip(7)"
name: "ocf_heartbeat_gcp-vpc-move-vip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_gcp-vpc-move-vip/"
description: "ocf_heartbeat_gcp-vpc-move-vip – Floating IP Address or Range on Google Cloud Platform"
---

<p>ocf_heartbeat_gcp-vpc-move-vip – Floating IP Address or Range on Google Cloud Platform</p> <h2>SYNOPSIS</h2>
<pre><code>gcp-vpc-move-vip [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Floating IP Address or Range on Google Cloud Platform - Using Alias IP address functionality to attach a secondary IP range to a running instance</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>alias_ip</b></p>
<p>IP range to be added including CIDR netmask (e.g., 192.168.0.1/32)</p><p>(unique, required, string, no default)</p> <p><b>alias_range_name</b></p>
<p>Subnet name for the Alias IP</p><p>(optional, string, no default)</p> <p><b>hostlist</b></p>
<p>List of hosts in the cluster, separated by spaces</p><p>(optional, string, no default)</p> <p><b>project</b></p>
<p>Project ID of the instance. It can be useful to set this attribute if the instance is in a shared service project. Otherwise, the agent should be able to determine the project ID automatically.</p><p>(optional, string, default &quot;default&quot;)</p> <p><b>serviceaccount</b></p>
<p>Path to Service account JSON file</p><p>(optional, string, no default)</p> <p><b>stackdriver_logging</b></p>
<p>If enabled (set to true), IP failover logs will be posted to stackdriver logging</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 300s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 15s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 15s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 15s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 15s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a gcp-vpc-move-vip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_gcp-vpc-move-vip ocf:heartbeat:gcp-vpc-move-vip \
  params \
    alias_ip=<i>string</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;60s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a gcp-vpc-move-vip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_gcp-vpc-move-vip ocf:heartbeat:gcp-vpc-move-vip \
  alias_ip=<i>string</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;60s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
