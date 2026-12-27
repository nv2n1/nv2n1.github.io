---
title: "ocf_heartbeat_mdraid(7)"
name: "ocf_heartbeat_mdraid"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_mdraid/"
description: "ocf_heartbeat_mdraid – Manages Linux software RAID (MD) devices on shared storage"
---

<p>ocf_heartbeat_mdraid – Manages Linux software RAID (MD) devices on shared storage</p> <h2>SYNOPSIS</h2>
<pre><code>mdraid [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages Linux software RAID (MD) devices on a shared storage medium ensuring that non-clustered MD arrays are prohibited from starting cloned (which would cause data corruption (e.g., on raid6 arrays) unless forced (see force_clones parameter). Clustered MD RAID layouts (see below) will be discovered and allowed cloning by default; no need to set force_clones.</p>
<p>It uses <a href="/docs/linux/man/8-mdadm/">mdadm</a>(8) to start, stop, and monitor the MD devices.</p>
<p>Supported clustered (i.e., clonable active-active) arrays are linear, raid0, and clustered raid1/raid10 (i.e. <a href="/docs/linux/man/8-mdadm/">mdadm</a>(8) created with</p>
<p>--bitmap=clustered).</p>
<p>Option: OCF_CHECK_LEVEL</p>
<p>When OCF_CHECK_LEVEL is set to any number greater than 0, the standard monitor operation (including probe) will check the array and attempt recovery sequence to re-add devices if any failed device exists. By default, OCF_CHECK_LEVEL is unset, and this is disabled.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>mdadm_conf</b></p>
<p>The MD RAID configuration file (e.g., /etc/mdadm.conf).</p><p>(required, string, no default)</p> <p><b>md_dev</b></p>
<p>MD array block device to use (e.g., /dev/md0 or /dev/md/3). With shared access to the array's storage, this should preferably be a clustered raid1 or raid10 array created with --bitmap=clustered, assuming its resource will be cloned (i.e., active-active access).</p><p>One or more block devices to use, space separated. Alternatively, set to &quot;auto&quot; to manage all devices specified in mdadm_conf. Be sure to disable auto-assembly for the resource-managed arrays!</p>
<p>(required, string, no default)</p> <p><b>force_stop</b></p>
<p>If processes or kernel threads are using the array, it cannot be stopped. We will try to stop processes, first by sending TERM and then, if that doesn't help in seconds, using KILL. The <a href="/docs/linux/man/8-lsof/">lsof</a>(8) program is required to get the list of array users. Of course, the kernel threads cannot be stopped this way. If the processes are critical for data integrity, then set this parameter to false. Note that in that case the stop operation will fail and the node will be fenced.</p><p>(optional, boolean, default false)</p> <p><b>wait_for_udev</b></p>
<p>Wait until udevd creates a device in the start operation. On a normally loaded host this should happen quickly, but you may be unlucky. If you are not using udev set this to &quot;no&quot;.</p><p>(optional, boolean, default true)</p> <p><b>force_clones</b></p>
<p>Activating the same, non-clustered MD RAID array (i.e. single-host raid1/4/5/6/10) on multiple nodes at the same time will result in data corruption and thus is forbidden by default.</p><p>A safe example could be an (exotic) array that is only named identically across all nodes, but is in fact based on distinct (non-shared) storage.</p>
<p>Only set this to &quot;true&quot; if you know what you are doing!</p>
<p>(optional, boolean, default false)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 20s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a mdraid resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_mdraid ocf:heartbeat:mdraid \
  params \
    mdadm_conf=<i>string</i> \
    md_dev=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a mdraid resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_mdraid ocf:heartbeat:mdraid \
  mdadm_conf=<i>string</i> \
  md_dev=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
