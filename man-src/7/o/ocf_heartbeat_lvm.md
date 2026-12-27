---
title: "ocf_heartbeat_lvm(7)"
name: "ocf_heartbeat_lvm"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_lvm/"
description: "ocf_heartbeat_LVM – Controls the availability of an LVM Volume Group"
---

<p>ocf_heartbeat_LVM – Controls the availability of an LVM Volume Group</p> <h2>SYNOPSIS</h2>
<pre><code>LVM [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for LVM. It manages an Linux Volume Manager volume (LVM) as an HA resource.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>volgrpname</b></p>
<p>The name of volume group.</p><p>(unique, required, string, no default)</p> <p><b>exclusive</b></p>
<p>If set, the volume group will be activated exclusively. This option works one of two ways. If the volume group has the cluster attribute set, then the volume group will be activated exclusively using clvmd across the cluster. If the cluster attribute is not set, the volume group will be activated exclusively using a tag and the volume_list filter. When the tag option is in use, the volume_list in lvm.con must be initialized. This can be as simple as setting 'volume_list = []' depending on your setup.</p><p>(optional, boolean, default false)</p> <p><b>tag</b></p>
<p>If &quot;exclusive&quot; is set on a non clustered volume group, this overrides the tag to be used.</p><p>(optional, string, default &quot;pacemaker&quot;)</p> <p><b>partial_activation</b></p>
<p>If set, the volume group will be activated partially even with some physical volumes missing. It helps to set to true when using mirrored logical volumes.</p><p>(optional, string, default &quot;false&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 30s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 30s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 30s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 30s. Suggested interval: 10s.</p>
<p><b>methods</b></p>
<p>Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a LVM resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_LVM ocf:heartbeat:LVM \
  params \
    volgrpname=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a LVM resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_LVM ocf:heartbeat:LVM \
  volgrpname=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;30s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
