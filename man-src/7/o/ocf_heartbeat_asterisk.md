---
title: "ocf_heartbeat_asterisk(7)"
name: "ocf_heartbeat_asterisk"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_asterisk/"
description: "ocf_heartbeat_asterisk – Manages an Asterisk PBX"
---

<p>ocf_heartbeat_asterisk – Manages an Asterisk PBX</p> <h2>SYNOPSIS</h2>
<pre><code>asterisk [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource agent for the Asterisk PBX. May manage an Asterisk PBX telephony system or a clone set that forms an Asterisk distributed device setup.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>binary</b></p>
<p>Location of the Asterisk PBX server binary</p><p>(optional, string, default &quot;asterisk&quot;)</p> <p><b>canary_binary</b></p>
<p>Location of the Asterisk PBX Canary server binary</p><p>(optional, string, default &quot;astcanary&quot;)</p> <p><b>config</b></p>
<p>The Asterisk PBX configuration file</p><p>(optional, string, default &quot;/etc/asterisk/asterisk.conf&quot;)</p> <p><b>user</b></p>
<p>User running Asterisk PBX daemon</p><p>(optional, string, default &quot;asterisk&quot;)</p> <p><b>group</b></p>
<p>Group running Asterisk PBX daemon (for logfile and directory permissions)</p><p>(optional, string, default &quot;asterisk&quot;)</p> <p><b>additional_parameters</b></p>
<p>Additional parameters which are passed to the Asterisk PBX on startup (e.g. -L &lt;load&gt; or -M &lt;value&gt;).</p><p>(optional, string, default &quot;-g -vvv&quot;)</p> <p><b>realtime</b></p>
<p>Determines whether the Asterisk PBX daemon will be run with realtime priority or not.</p><p>(optional, boolean, default false)</p> <p><b>maxfiles</b></p>
<p>Determines how many files the Asterisk PBX is allowed to open at a time. Helps to fix the 'Too many open files' error message.</p><p>(optional, integer, default 8192)</p> <p><b>monitor_sipuri</b></p>
<p>A SIP URI to check when monitoring. During monitor, the agent will attempt to do a SIP OPTIONS request against this URI. Requires the sipsak utility to be present and executable. If unset, the agent does no SIP URI monitoring.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 20s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a asterisk resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_asterisk ocf:heartbeat:asterisk \
  op monitor timeout=&quot;30s&quot; interval=&quot;20s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a asterisk resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_asterisk ocf:heartbeat:asterisk \
  op monitor timeout=&quot;30s&quot; interval=&quot;20s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
