---
title: "ocf_heartbeat_gcp-pd-move(7)"
name: "ocf_heartbeat_gcp-pd-move"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_gcp-pd-move/"
description: "ocf_heartbeat_gcp-pd-move – Attach/Detach a persistent disk on current GCP instance"
---

<p>ocf_heartbeat_gcp-pd-move – Attach/Detach a persistent disk on current GCP instance</p> <h2>SYNOPSIS</h2>
<pre><code>gcp-pd-move [start | stop | monitor | meta-data]</code></pre><h2>DESCRIPTION</h2>
<p>Resource Agent that can attach or detach a regional/zonal disk on current GCP instance. Requirements :</p>
<p>- Disk has to be properly created as regional/zonal in order to be used correctly.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>disk_name</b></p>
<p>The name of the GCP disk.</p><p>(unique, required, string, no default)</p> <p><b>disk_scope</b></p>
<p>Disk scope</p><p>(optional, string, default &quot;detect&quot;)</p> <p><b>disk_csek_file</b></p>
<p>Path to a Customer-Supplied Encryption Key (CSEK) key file</p><p>(optional, string, no default)</p> <p><b>mode</b></p>
<p>Attachment mode (READ_WRITE, READ_ONLY)</p><p>(optional, string, default &quot;READ_WRITE&quot;)</p> <p><b>device_name</b></p>
<p>An optional name that indicates the disk name the guest operating system will see.</p><p>(optional, boolean, default false)</p> <p><b>stackdriver_logging</b></p>
<p>Use stackdriver_logging output to global resource (yes, true, enabled)</p><p>(optional, string, default &quot;no&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 300s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 15s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 15s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a gcp-pd-move resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_gcp-pd-move ocf:heartbeat:gcp-pd-move \
  params \
    disk_name=<i>string</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a gcp-pd-move resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_gcp-pd-move ocf:heartbeat:gcp-pd-move \
  disk_name=<i>string</i> \
  op monitor timeout=&quot;15s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
