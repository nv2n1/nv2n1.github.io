---
title: "ocf_heartbeat_mailto(7)"
name: "ocf_heartbeat_mailto"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_mailto/"
description: "ocf_heartbeat_MailTo – Notifies recipients by email in the event of resource takeover"
---

<p>ocf_heartbeat_MailTo – Notifies recipients by email in the event of resource takeover</p> <h2>SYNOPSIS</h2>
<pre><code>MailTo [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This is a resource agent for MailTo. It sends email to a sysadmin whenever a takeover occurs.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>email</b></p>
<p>The email address of sysadmin.</p><p>(required, string, no default)</p> <p><b>subject</b></p>
<p>The subject of the email.</p><p>(optional, string, default &quot;Resource Group&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 10s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 10s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 10s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a MailTo resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_MailTo ocf:heartbeat:MailTo \
  params \
    email=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a MailTo resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_MailTo ocf:heartbeat:MailTo \
  email=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;10s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
