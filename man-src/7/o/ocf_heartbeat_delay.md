---
title: "ocf_heartbeat_delay(7)"
name: "ocf_heartbeat_delay"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_delay/"
description: "ocf_heartbeat_Delay – Waits for a defined timespan"
---

<p>ocf_heartbeat_Delay – Waits for a defined timespan</p> <h2>SYNOPSIS</h2>
<pre><code>Delay [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This script is a resource for introducing a delay.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>startdelay</b></p>
<p>How long in seconds to delay on start operation.</p><p>(optional, integer, default 20)</p> <p><b>stopdelay</b></p>
<p>How long in seconds to delay on stop operation.</p><p>(optional, integer, default 30)</p> <p><b>mondelay</b></p>
<p>How long in seconds to delay on monitor operation.</p><p>(optional, integer, default 30)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 40s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 40s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 40s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Delay resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Delay ocf:heartbeat:Delay \
  op monitor depth=&quot;0&quot; timeout=&quot;40s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Delay resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Delay ocf:heartbeat:Delay \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;40s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
