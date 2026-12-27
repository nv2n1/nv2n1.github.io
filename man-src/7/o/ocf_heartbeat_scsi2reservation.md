---
title: "ocf_heartbeat_scsi2reservation(7)"
name: "ocf_heartbeat_scsi2reservation"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_scsi2reservation/"
description: "ocf_heartbeat_scsi2reservation – scsi-2 reservation"
---

<p>ocf_heartbeat_scsi2reservation – scsi-2 reservation</p> <h2>SYNOPSIS</h2>
<pre><code>scsi2reservation [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The scsi-2-reserve resource agent is a place holder for SCSI-2 reservation. A healthy instance of scsi-2-reserve resource, indicates the own of the specified SCSI device. This resource agent depends on the scsi_reserve from scsires package, which is Linux specific.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>scsi_reserve</b></p>
<p>The scsi_reserve is a command from scsires package. It helps one to issue SCSI-2 reservation on SCSI devices.</p><p>(optional, string, default &quot;/usr/sbin/scsi_reserve&quot;)</p> <p><b>sharedisk</b></p>
<p>The shared disk that can be reserved.</p><p>(optional, string, default &quot;/dev/sdb&quot;)</p> <p><b>start_loop</b></p>
<p>We are going to try several times before giving up. Start_loop indicates how many times we are going to re-try.</p><p>(optional, string, default &quot;10&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 300s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 100s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a scsi2reservation resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_scsi2reservation ocf:heartbeat:scsi2reservation \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;20s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a scsi2reservation resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_scsi2reservation ocf:heartbeat:scsi2reservation \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;20s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
