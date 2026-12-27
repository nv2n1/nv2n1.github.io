---
title: "ocf_heartbeat_pound(7)"
name: "ocf_heartbeat_pound"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_pound/"
description: "ocf_heartbeat_pound – Manage a Pound instance"
---

<p>ocf_heartbeat_pound – Manage a Pound instance</p> <h2>SYNOPSIS</h2>
<pre><code>pound [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>The Pound Resource Agent can manage Pound instances.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>config</b></p>
<p>The Pound configuration file that Pound should manage, for example &quot;/etc/pound.cfg&quot;.</p><p>(unique, required, string, no default)</p> <p><b>name</b></p>
<p>Override the name of the instance that should be given to Pound (defaults to the resource identifier).</p><p>(unique, optional, string, default &quot;RESOURCE_ID&quot;)</p> <p><b>pid</b></p>
<p>Write the process's PID to the specified file. The default will include the specified name, i.e.: &quot;/var/run/pound_production.pid&quot;. Unlike what this help message shows, it is most likely not necessary to change this parameter.</p><p>(unique, optional, string, default &quot;/var/run/pound_RESOURCE_ID.pid&quot;)</p> <p><b>binary</b></p>
<p>This is used to start Pound server. Normally use pound.</p><p>(optional, string, default &quot;pound&quot;)</p> <p><b>ctl_binary</b></p>
<p>This is used to watch Pound status via Unix socket. Normally use poundctl.</p><p>(optional, string, default &quot;poundctl&quot;)</p> <p><b>socket_path</b></p>
<p>Write the process's Unix socket. This parameter is same 'Control' parameter in configuration file, i.e.: Control &quot;/var/lib/pound/pound.cfg&quot;.</p><p>(optional, string, default &quot;/var/lib/pound/pound.cfg&quot;)</p> <p><b>maxfiles</b></p>
<p>Determines how many files pound is allowed to open at a time. Helps to fix the 'Too many open files' error message.</p><p>(optional, integer, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a pound resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_pound ocf:heartbeat:pound \
  params \
    config=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a pound resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_pound ocf:heartbeat:pound \
  config=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
