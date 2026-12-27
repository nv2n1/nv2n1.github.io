---
title: "ocf_heartbeat_nfsnotify(7)"
name: "ocf_heartbeat_nfsnotify"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nfsnotify/"
description: "ocf_heartbeat_nfsnotify – sm-notify reboot notifications"
---

<p>ocf_heartbeat_nfsnotify – sm-notify reboot notifications</p> <h2>SYNOPSIS</h2>
<pre><code>nfsnotify [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This agent sends NFSv3 reboot notifications to clients which informs clients to reclaim locks.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>source_host</b></p>
<p>Comma separated list of floating IP addresses or host names that clients use to access the nfs service. This will be used to set the source address and mon_name of the SN_NOTIFY reboot notifications.</p><p>(optional, string, no default)</p> <p><b>notify_args</b></p>
<p>Additional arguments to send to the sm-notify command. By default this agent will always set sm-notify's '-f' option. When the source_host option is set, the '-v' option will be used automatically to set the proper source address. Any additional sm-notify arguments set with this option will be used in addition to the previous default arguments.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 90s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 90s. Suggested interval: 30s.</p>
<p><b>reload</b></p>
<p>Suggested minimum timeout: 90s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a nfsnotify resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nfsnotify ocf:heartbeat:nfsnotify \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nfsnotify resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nfsnotify ocf:heartbeat:nfsnotify \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
