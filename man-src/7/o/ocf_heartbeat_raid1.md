---
title: "ocf_heartbeat_raid1(7)"
name: "ocf_heartbeat_raid1"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_raid1/"
description: "ocf_heartbeat_Raid1 – Manages Linux software RAID (MD) devices on shared storage"
---

<p>ocf_heartbeat_Raid1 – Manages Linux software RAID (MD) devices on shared storage</p> <h2>SYNOPSIS</h2>
<pre><code>Raid1 [start | stop | status | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages Linux software RAID (MD) devices on a shared storage medium. It uses <a href="/docs/linux/man/8-mdadm/">mdadm</a>(8) to start, stop, and monitor the MD devices. Raidtools are supported, but deprecated. See https://raid.wiki.kernel.org/index.php/Linux_Raid for more information.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>raidconf</b></p>
<p>The RAID configuration file, e.g. /etc/mdadm.conf.</p><p>(required, string, no default)</p> <p><b>raiddev</b></p>
<p>One or more block devices to use, space separated. Alternatively, set to &quot;auto&quot; to manage all devices specified in raidconf.</p><p>(required, string, no default)</p> <p><b>homehost</b></p>
<p>The value for the homehost directive; this is an mdadm feature to protect RAIDs against being activated by accident. It is recommended to create RAIDs managed by the cluster with &quot;homehost&quot; set to a special value, so they are not accidentally auto-assembled by nodes not supposed to own them.</p><p>(optional, string, no default)</p> <p><b>force_stop</b></p>
<p>If processes or kernel threads are using the array, it cannot be stopped. We will try to stop processes, first by sending TERM and then, if that doesn't help in 3 seconds, using KILL. The <a href="/docs/linux/man/8-lsof/">lsof</a>(8) program is required to get the list of array users. Of course, the kernel threads cannot be stopped this way. If the processes are critical for data integrity, then set this parameter to false. Note that in that case the stop operation will fail and the node will be fenced.</p><p>(optional, boolean, default true)</p> <p><b>udev</b></p>
<p>Wait until udevd creates a device in the start operation. On a normally loaded host this should happen quickly, but you may be unlucky. If you are not using udev set this to &quot;no&quot;.</p><p>(optional, boolean, default true)</p> <p><b>force_clones</b></p>
<p>Activating the same md RAID array on multiple nodes at the same time will result in data corruption and thus is forbidden by default.</p><p>A safe example could be an array that is only named identically across all nodes, but is in fact distinct.</p>
<p>Only set this to &quot;true&quot; if you know what you are doing!</p>
<p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>status</b></p>
<p>Performs a status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Raid1 resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Raid1 ocf:heartbeat:Raid1 \
  params \
    raidconf=<i>string</i> \
    raiddev=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Raid1 resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Raid1 ocf:heartbeat:Raid1 \
  raidconf=<i>string</i> \
  raiddev=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
