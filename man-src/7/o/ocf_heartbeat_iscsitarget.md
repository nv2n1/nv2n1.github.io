---
title: "ocf_heartbeat_iscsitarget(7)"
name: "ocf_heartbeat_iscsitarget"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_iscsitarget/"
description: "ocf_heartbeat_iSCSITarget – iSCSI target export agent"
---

<p>ocf_heartbeat_iSCSITarget – iSCSI target export agent</p> <h2>SYNOPSIS</h2>
<pre><code>iSCSITarget [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Manages iSCSI targets. An iSCSI target is a collection of SCSI Logical Units (LUs) exported via a daemon that speaks the iSCSI protocol.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>implementation</b></p>
<p>The iSCSI target daemon implementation. Must be one of &quot;iet&quot;, &quot;tgt&quot;, &quot;lio&quot;, &quot;lio-t&quot;, or &quot;scst&quot;. If unspecified, an implementation is selected based on the availability of management utilities, with &quot;iet&quot; being tried first, then &quot;tgt&quot;, then &quot;lio&quot;, then &quot;lio-t&quot;, then &quot;scst&quot;.</p><p>(optional, string, no default)</p> <p><b>iqn</b></p>
<p>The target iSCSI Qualified Name (IQN). Should follow the conventional &quot;iqn.yyyy-mm.&lt;reversed domain name&gt;[:identifier]&quot; syntax.</p><p>(unique, required, string, no default)</p> <p><b>tid</b></p>
<p>The iSCSI target ID. Required for tgt.</p><p>(unique, optional, integer, no default)</p> <p><b>portals</b></p>
<p>iSCSI network portal addresses. Not supported by all implementations. If unset, the default is to create one portal that listens on .</p><p>(optional, string, default &quot;0.0.0.0:3260&quot;)</p> <p><b>iser_portals</b></p>
<p>iSCSI iSER network portal addresses. Not supported by all implementations.</p><p>(optional, string, no default)</p> <p><b>allowed_initiators</b></p>
<p>Allowed initiators. A space-separated list of initiators allowed to connect to this target. Initiators may be listed in any syntax the target implementation allows. If this parameter is empty or not set, access to this target will be allowed from any initiator.</p><p>(optional, string, no default)</p> <p><b>incoming_username</b></p>
<p>A username used for incoming initiator authentication. If unspecified, allowed initiators will be able to log in without authentication. This is a unique parameter, as it not allowed to re-use a single username across multiple target instances.</p><p>(unique, optional, string, no default)</p> <p><b>incoming_password</b></p>
<p>A password used for incoming initiator authentication.</p><p>(optional, string, no default)</p> <p><b>additional_parameters</b></p>
<p>Additional target parameters. A space-separated list of &quot;name=value&quot; pairs which will be passed through to the iSCSI daemon's management interface. The supported parameters are implementation dependent. Neither the name nor the value may contain whitespace.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 10s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a iSCSITarget resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_iSCSITarget ocf:heartbeat:iSCSITarget \
  params \
    iqn=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a iSCSITarget resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_iSCSITarget ocf:heartbeat:iSCSITarget \
  iqn=<i>string</i> \
  op monitor timeout=&quot;10s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
