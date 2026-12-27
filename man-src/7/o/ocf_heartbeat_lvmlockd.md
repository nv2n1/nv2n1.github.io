---
title: "ocf_heartbeat_lvmlockd(7)"
name: "ocf_heartbeat_lvmlockd"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_lvmlockd/"
description: "ocf_heartbeat_lvmlockd – This agent manages the lvmlockd daemon"
---

<p>ocf_heartbeat_lvmlockd – This agent manages the lvmlockd daemon</p> <h2>SYNOPSIS</h2>
<pre><code>lvmlockd [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This agent manages the lvmlockd daemon. &quot;lvmlockd&quot; is like &quot;clvmd&quot;. Both are used by LVM commands to coordinate access to shared storage, but with different design and implementations. &quot;lvmlockd&quot; can use two lock managers: dlm and sanlock. This agent only supports &quot;dlm + lvmlockd&quot;. If dlm (or corosync) are already being used by other cluster software, you are advised to select dlm, then configure &quot;controld&quot; resource agent for dlm and this agent for &quot;lvmlockd&quot;. Otherwise, consider sanlock for &quot;lvmlockd&quot; if dlm/corosync is not required.</p>
<p>Using lvmlockd requires the settings in LVM configuration file (/etc/lvm/lvm.conf): &quot;locking_type = 1&quot; and &quot;use_lvmlockd = 1&quot;. This RA will change the settings respectively if needed.</p>
<p>For more information, refer to manpage lvmlockd.8.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>pidfile</b></p>
<p>pid file</p><p>(optional, string, default &quot;/run/lvmlockd.pid&quot;)</p> <p><b>socket_path</b></p>
<p>Set the socket path to listen on.</p><p>(optional, string, default &quot;/run/lvm/lvmlockd.socket&quot;)</p> <p><b>syslog_priority</b></p>
<p>Write log messages from this level up to syslog.</p><p>(optional, string, default &quot;warning&quot;)</p> <p><b>adopt</b></p>
<p>Adopt locks from a previous instance of lvmlockd.</p><p>(optional, integer, default 1)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 90s. Suggested interval: 30s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a lvmlockd resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_lvmlockd ocf:heartbeat:lvmlockd \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a lvmlockd resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_lvmlockd ocf:heartbeat:lvmlockd \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
