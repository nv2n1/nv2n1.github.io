---
title: "ocf_heartbeat_audiblealarm(7)"
name: "ocf_heartbeat_audiblealarm"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_audiblealarm/"
description: "ocf_heartbeat_AudibleAlarm – Emits audible beeps at a configurable interval"
---

<p>ocf_heartbeat_AudibleAlarm – Emits audible beeps at a configurable interval</p> <h2>SYNOPSIS</h2>
<pre><code>AudibleAlarm [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for AudibleAlarm. It sets an audible alarm running by beeping at a set interval.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>nodelist</b></p>
<p>The node list that should never sound the alarm.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 10s.</p>
<p><b>restart</b></p>
<p>Suggested minimum timeout: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a AudibleAlarm resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_AudibleAlarm ocf:heartbeat:AudibleAlarm \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a AudibleAlarm resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_AudibleAlarm ocf:heartbeat:AudibleAlarm \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
