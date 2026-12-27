---
title: "ocf_heartbeat_iscsi(7)"
name: "ocf_heartbeat_iscsi"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_iscsi/"
description: "ocf_heartbeat_iscsi – Manages a local iSCSI initiator and its connections to iSCSI targets"
---

<p>ocf_heartbeat_iscsi – Manages a local iSCSI initiator and its connections to iSCSI targets</p> <h2>SYNOPSIS</h2>
<pre><code>iscsi [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>OCF Resource Agent for iSCSI. Add (start) or remove (stop) iSCSI targets.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>portal</b></p>
<p>The iSCSI portal address in the form: {ip_address|hostname}[&quot;:&quot;port]</p><p>(required, string, no default)</p> <p><b>target</b></p>
<p>The iSCSI target IQN.</p><p>(unique, required, string, no default)</p> <p><b>discovery_type</b></p>
<p>Target discovery type. Check the open-iscsi documentation for supported discovery types.</p><p>(optional, string, default &quot;sendtargets&quot;)</p> <p><b>iscsiadm</b></p>
<p>open-iscsi administration utility binary.</p><p>(optional, string, default &quot;iscsiadm&quot;)</p> <p><b>udev</b></p>
<p>If the next resource depends on the udev creating a device then we wait until it is finished. On a normally loaded host this should be done quickly, but you may be unlucky. If you are not using udev set this to &quot;no&quot;, otherwise we will spin in a loop until a timeout occurs.</p><p>(optional, string, default &quot;yes&quot;)</p> <p><b>try_recovery</b></p>
<p>If the iSCSI session exists but is currently inactive/broken, which is most probably due to network problems, the iSCSI layer will try to recover. If this parameter is set to true, we'll wait for the recovery to succeed. In that case the monitor operation can only time out so you should set the monitor op timeout attribute appropriately.</p><p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 120s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 120s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a iscsi resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_iscsi ocf:heartbeat:iscsi \
  params \
    portal=<i>string</i> \
    target=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;120s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a iscsi resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_iscsi ocf:heartbeat:iscsi \
  portal=<i>string</i> \
  target=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;120s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
