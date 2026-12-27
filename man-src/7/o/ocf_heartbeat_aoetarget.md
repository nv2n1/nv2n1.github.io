---
title: "ocf_heartbeat_aoetarget(7)"
name: "ocf_heartbeat_aoetarget"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_aoetarget/"
description: "ocf_heartbeat_AoEtarget – Manages ATA-over-Ethernet (AoE) target exports"
---

<p>ocf_heartbeat_AoEtarget – Manages ATA-over-Ethernet (AoE) target exports</p> <h2>SYNOPSIS</h2>
<pre><code>AoEtarget [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages an ATA-over-Ethernet (AoE) target using vblade. It exports any block device, or file, as an AoE target using the specified Ethernet device, shelf, and slot number.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>device</b></p>
<p>The local block device (or file) to export as an AoE target.</p><p>(required, string, no default)</p> <p><b>nic</b></p>
<p>The local Ethernet interface to use for exporting this AoE target.</p><p>(required, string, default &quot;eth0&quot;)</p> <p><b>shelf</b></p>
<p>The AoE shelf number to use when exporting this target.</p><p>(optional, integer, no default)</p> <p><b>slot</b></p>
<p>The AoE slot number to use when exporting this target.</p><p>(required, integer, no default)</p> <p><b>pid</b></p>
<p>The file to record the daemon pid to.</p><p>(unique, optional, string, default &quot;/run/resource-agents/AoEtarget-RESOURCE_ID.pid&quot;)</p> <p><b>binary</b></p>
<p>Location of the vblade binary.</p><p>(optional, string, default &quot;/usr/sbin/vblade&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 15s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 15s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 15s. Suggested interval: 10s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 15s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 15s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a AoEtarget resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_AoEtarget ocf:heartbeat:AoEtarget \
  params \
    device=<i>string</i> \
    nic=&quot;eth0&quot; \
    slot=<i>integer</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a AoEtarget resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_AoEtarget ocf:heartbeat:AoEtarget \
  device=<i>string</i> \
  nic=&quot;eth0&quot; \
  slot=<i>integer</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
