---
title: "ocf_heartbeat_xinetd(7)"
name: "ocf_heartbeat_xinetd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_xinetd/"
description: "ocf_heartbeat_Xinetd – Manages a service of Xinetd"
---

<p>ocf_heartbeat_Xinetd – Manages a service of Xinetd</p> <h2>SYNOPSIS</h2>
<pre><code>Xinetd [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for Xinetd. It starts/stops services managed by xinetd by enabling or disabling them in the configuration file.</p>
<p>The xinetd daemon itself must be running: we are not going to start or stop it ourselves.</p>
<p>All services should have a line saying either &quot;disable=yes&quot; or &quot;disable=no&quot;. The script just changes those settings before reloading xinetd.</p>
<p>Important: in case the services managed by the cluster are the only ones enabled, you should specify the -stayalive option for xinetd or it will exit on Heartbeat stop. Alternatively, you may enable some internal service such as echo.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>service</b></p>
<p>The name of the service managed by xinetd.</p><p>(required, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>restart</b></p>
<p>Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Xinetd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Xinetd ocf:heartbeat:Xinetd \
  params \
    service=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Xinetd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Xinetd ocf:heartbeat:Xinetd \
  service=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
