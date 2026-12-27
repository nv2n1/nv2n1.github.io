---
title: "ocf_heartbeat_linuxscsi(7)"
name: "ocf_heartbeat_linuxscsi"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_linuxscsi/"
description: "ocf_heartbeat_LinuxSCSI – Enables and disables SCSI devices through the kernel SCSI hot-plug subsystem (deprecated)"
---

<p>ocf_heartbeat_LinuxSCSI – Enables and disables SCSI devices through the kernel SCSI hot-plug subsystem (deprecated)</p> <h2>SYNOPSIS</h2>
<pre><code>LinuxSCSI [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Deprecation warning: This agent makes use of Linux SCSI hot-plug functionality which has been superseded by SCSI reservations. It is deprecated and may be removed from a future release. See the scsi2reservation and sfex agents for alternatives. -- This is a resource agent for LinuxSCSI. It manages the availability of a SCSI device from the point of view of the linux kernel. It make Linux believe the device has gone away, and it can make it come back again.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>scsi</b></p>
<p>The SCSI instance to be managed.</p><p>(required, string, no default)</p> <p><b>ignore_deprecation</b></p>
<p>If set to true, suppresses the deprecation warning for this agent.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a LinuxSCSI resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_LinuxSCSI ocf:heartbeat:LinuxSCSI \
  params \
    scsi=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a LinuxSCSI resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_LinuxSCSI ocf:heartbeat:LinuxSCSI \
  scsi=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
