---
title: "ocf_heartbeat_jira(7)"
name: "ocf_heartbeat_jira"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_jira/"
description: "ocf_heartbeat_jira – JIRA OCF RA"
---

<p>ocf_heartbeat_jira – JIRA OCF RA</p> <h2>SYNOPSIS</h2>
<pre><code>jira [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF Resource Agent to manage JIRA software</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>statusurl</b></p>
<p>Status URL for JIRA monitoring</p><p>(optional, string, default &quot;http://localhost:8080/status&quot;)</p> <p><b>java_home</b></p>
<p>Java Home in the Linux instance</p><p>(optional, string, default &quot;/usr/lib/jvm/jre&quot;)</p> <p><b>jira_installation</b></p>
<p>JIRA installation directory (binaries, ... etc)</p><p>(required, string, no default)</p> <p><b>jira_user</b></p>
<p>User to run Jira software with</p><p>(optional, string, default &quot;jira&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 300s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 300s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 20s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a jira resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_jira ocf:heartbeat:jira \
  params \
    jira_installation=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a jira resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_jira ocf:heartbeat:jira \
  jira_installation=<i>string</i> \
  op monitor timeout=&quot;30s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
