---
title: "ocf_heartbeat_NodeUtilization(7)"
name: "ocf_heartbeat_nodeutilization"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nodeutilization/"
description: "ocf_heartbeat_NodeUtilization – Node Utilization"
---

<p>ocf_heartbeat_NodeUtilization – Node Utilization</p> <h2>SYNOPSIS</h2>
<pre><code>NodeUtilization [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The Node Utilization agent detects system parameters like available CPU, host memory and hypervisor memory availability, and adds them into the CIB for each node using crm_attribute. Run the agent as a clone resource to have it populate these parameters on each node. Note: Setting hv_memory only works with Xen at the moment, using the xl or xm command line tools.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>dynamic</b></p>
<p>If set, parameters will be updated if there are differences between the HA parameters and the system values when running the monitor action. If not set, the parameters will be set once when the resource instance starts.</p><p>(optional, boolean, default true)</p> <p><b>utilization_cpu</b></p>
<p>Enable setting node CPU utilization limit.</p><p>(optional, boolean, default true)</p> <p><b>utilization_cpu_reservation</b></p>
<p>Subtract this value when setting the CPU utilization parameter.</p><p>(optional, integer, default 1)</p> <p><b>utilization_host_memory</b></p>
<p>Enable setting available host memory.</p><p>(optional, boolean, default true)</p> <p><b>utilization_host_memory_reservation</b></p>
<p>Subtract this value when setting host memory utilization, in MB.</p><p>(optional, integer, default 512)</p> <p><b>utilization_hv_memory</b></p>
<p>Enable setting available hypervisor memory.</p><p>(optional, boolean, default true)</p> <p><b>utilization_hv_memory_reservation</b></p>
<p>Subtract this value when setting hypervisor memory utilization, in MB.</p><p>(optional, integer, default 512)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 100s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 60s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a NodeUtilization resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_NodeUtilization ocf:heartbeat:NodeUtilization \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a NodeUtilization resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_NodeUtilization ocf:heartbeat:NodeUtilization \
  op monitor timeout=&quot;20s&quot; interval=&quot;60s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
