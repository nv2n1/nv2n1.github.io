---
title: "ocf_heartbeat_ocivip(7)"
name: "ocf_heartbeat_ocivip"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ocivip/"
description: "ocf_heartbeat_ocivip – OCI Secondary Private IP Address for Compute instances Resource Agent"
---

<p>ocf_heartbeat_ocivip – OCI Secondary Private IP Address for Compute instances Resource Agent</p> <h2>SYNOPSIS</h2>
<pre><code>ocivip [start | stop | monitor | migrate_to | migrate_from | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent for OCI Compute instance Secondary Private IP Addresses.</p>
<p>It manages OCI Secondary Private IP Addresses for Compute instances with oci cli.</p>
<p>See https://docs.oracle.com/en-us/iaas/Content/API/Concepts/cliconcepts.htm for more information about oci cli.</p>
<p>Prerequisites:</p>
<p>- OCI CLI installed (https://docs.oracle.com/en-us/iaas/Content/API/SDKDocs/climanualinst.htm)</p>
<p>- jq installed</p>
<p>- dynamic group with a policy attacched</p>
<p>- the policy must have this statement: allow dynamic-group GROUP_NAME to use virtual-network-family in compartment id COMPARTMENT_ID</p>
<p>- a reserved secondary private IP address for Compute Instances high availability</p>
<p>This resource agent may be configured for <i>native migration</i> if available in the cluster manager. For Pacemaker, the <i>allow-migrate=&quot;true&quot;</i> meta attribute enables native migration.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ocicli</b></p>
<p>OCI Command line interface (CLI) tools</p><p>(optional, string, default &quot;/usr/local/bin/oci&quot;)</p> <p><b>secondary_private_ip</b></p>
<p>reserved secondary private ip for compute instance</p><p>(unique, required, string, no default)</p> <p><b>cidr_netmask</b></p>
<p>netmask for the secondary_private_ip</p><p>(optional, integer, default 24)</p> <p><b>interface_alias</b></p>
<p>numeric alias for the interface</p><p>(optional, integer, default 0)</p> <p><b>api_delay</b></p>
<p>a short delay between API calls, to avoid sending API too quick</p><p>(optional, integer, default 3)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 20s.</p>
<p><b>migrate_to</b></p>
<p>Executes steps necessary for migrating the resource <i>to</i> the node. Suggested minimum timeout: 30s.</p>
<p><b>migrate_from</b></p>
<p>Executes steps necessary for migrating the resource <i>away from</i> the node. Suggested minimum timeout: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate</b></p>
<p>Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a ocivip resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_ocivip ocf:heartbeat:ocivip \
  params \
    secondary_private_ip=<i>string</i> \
  meta allow-migrate=&quot;true&quot; \
  op monitor timeout=&quot;30s&quot; interval=&quot;20s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a ocivip resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_ocivip ocf:heartbeat:ocivip \
  secondary_private_ip=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;20s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
