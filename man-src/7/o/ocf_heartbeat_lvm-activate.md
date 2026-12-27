---
title: "ocf_heartbeat_LVM-activate(7)"
name: "ocf_heartbeat_lvm-activate"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_lvm-activate/"
description: "ocf_heartbeat_LVM-activate – This agent activates/deactivates logical volumes."
---

<p>ocf_heartbeat_LVM-activate – This agent activates/deactivates logical volumes.</p> <h2>SYNOPSIS</h2>
<pre><code>LVM-activate [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This agent manages LVM activation/deactivation work for a given volume group.</p>
<p>It supports the following modes, controlled by the vg_access_mode parameter:</p>
<p>* lvmlockd * system_id * clvmd * tagging</p>
<p>Notes:</p>
<p>1. There are two possible configuration combinations: lvmlockd+LVM-activate and clvm+LVM-activate. However, it is not possible to use both at the same time!</p>
<p>2. Put all &quot;lvmlockd&quot;/&quot;clvmd&quot; volume groups into auto management by the agent if using the cluster to manage at least one of them. If you manage some manually, the stop action of the lvmlockd agent may fail and the node may get fenced, because some DLM lockspaces might be in use and cannot be closed automatically.</p>
<p>3. The autoactivation property of volume group will be disabled when vg_access_mode is set to system_id.</p>
<p>Option: OCF_CHECK_LEVEL</p>
<p>The standard monitor operation of depth 0 checks if the VG or LV is valid. If you want deeper tests, set OCF_CHECK_LEVEL to 10:</p>
<p>10: read first 1 byte of the underlying device (raw read)</p>
<p>If there are many underlying devs in VG, it will only read one of the devs. This is not perfect solution for detecting underlying devices livable. e.g. iscsi SAN IO timeout will return EIO, and it makes monitor failed.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>vgname</b></p>
<p>The volume group name.</p><p>(required, string, no default)</p> <p><b>lvname</b></p>
<p>If set, only the specified LV will be activated.</p><p>(optional, string, no default)</p> <p><b>vg_access_mode</b></p>
<p>This option decides which solution will be used to protect the volume group in cluster environment. Optional solutions are: lvmlockd, clvmd, system_id and tagging.</p><p>(required, string, no default)</p> <p><b>activation_mode</b></p>
<p>The activation mode decides the visibility of logical volumes in the cluster. There are two different modes: &quot;shared&quot; for cluster filesystem and &quot;exclusive&quot; for local filesystem. With &quot;shared&quot;, an LV can be activated concurrently from multiple nodes. With &quot;exclusive&quot;, an LV can be activated by one node at a time.</p><p>This option only has effect on &quot;lvmlockd&quot;/&quot;clvmd&quot; vg_access_mode. For &quot;system_id&quot; and &quot;tagging&quot;, they always mean exclusive activation.</p>
<p>(optional, string, default &quot;exclusive&quot;)</p> <p><b>tag</b></p>
<p>The tag used for tagging activation mode.</p><p>(optional, string, default &quot;pacemaker&quot;)</p> <p><b>partial_activation</b></p>
<p>If set, the volume group will be activated partially even with some physical volumes missing. It helps to set to true when using mirrored logical volumes.</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>degraded_activation</b></p>
<p>Activate RAID LVs using the &quot;degraded&quot; activation mode. This allows RAID LVs to be activated with missing PVs if all data can be provided with RAID redundancy. The RAID level determines the number of PVs that are required for degraded activation to succeed. If fewer PVs are available, then degraded activation will fail. Also enable majority_pvs.</p><p>(optional, string, default &quot;false&quot;)</p> <p><b>majority_pvs</b></p>
<p>If set, the VG system ID can be reassigned to a new host if a majority of PVs in the VG are present. Otherwise, VG failover with system ID will fail when the VG is missing PVs. Also enable degraded_activation when RAID LVs are used.</p><p>(optional, string, default &quot;false&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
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
<p>The following is an example configuration for a LVM-activate resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_LVM-activate ocf:heartbeat:LVM-activate \
  params \
    vgname=<i>string</i> \
    vg_access_mode=<i>string</i> \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a LVM-activate resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_LVM-activate ocf:heartbeat:LVM-activate \
  vgname=<i>string</i> \
  vg_access_mode=<i>string</i> \
  op monitor timeout=&quot;90s&quot; interval=&quot;30s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
