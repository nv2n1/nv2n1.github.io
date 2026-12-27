---
title: "ocf_heartbeat_filesystem(7)"
name: "ocf_heartbeat_filesystem"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_filesystem/"
description: "ocf_heartbeat_Filesystem – Manages filesystem mounts"
---

<p>ocf_heartbeat_Filesystem – Manages filesystem mounts</p> <h2>SYNOPSIS</h2>
<pre><code>Filesystem [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Resource script for Filesystem. It manages a Filesystem on a shared storage medium.</p>
<p>The standard monitor operation of depth 0 (also known as probe) checks if the filesystem is mounted. If you want deeper tests, set OCF_CHECK_LEVEL to one of the following values:</p>
<p>10: read first 16 blocks of the device (raw read)</p>
<p>This doesn't exercise the filesystem at all, but the device on which the filesystem lives. This is noop for non-block devices such as NFS, SMBFS, or bind mounts.</p>
<p>20: test if a status file can be written and read</p>
<p>The status file must be writable by root. This is not always the case with an NFS mount, as NFS exports usually have the &quot;root_squash&quot; option set. In such a setup, you must either use read-only monitoring (depth=10), export with &quot;no_root_squash&quot; on your NFS server, or grant world write permissions on the directory where the status file is to be placed.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>device</b></p>
<p>The name of block device for the filesystem, or -U, -L options for mount, or NFS mount specification.</p><p>NOTE: On Linux /dev/disk/by-{uuid,label}/ are preferred to -U/-L.</p>
<p>(required, string, no default)</p> <p><b>directory</b></p>
<p>The mount point for the filesystem.</p><p>(required, string, no default)</p> <p><b>fstype</b></p>
<p>The type of filesystem to be mounted.</p><p>(required, string, no default)</p> <p><b>options</b></p>
<p>Any extra options to be given as -o options to mount.</p><p>For bind mounts, add &quot;bind&quot; here and set fstype to &quot;none&quot;. We will do the right thing for options such as &quot;bind,ro&quot;.</p>
<p>(optional, string, no default)</p> <p><b>statusfile_prefix</b></p>
<p>The prefix to be used for a status file for resource monitoring with depth 20. If you don't specify this parameter, all status files will be created in a separate directory.</p><p>(optional, string, default &quot;.Filesystem_status/&quot;)</p> <p><b>run_fsck</b></p>
<p>Specify how to decide whether to run fsck or not.</p><p>&quot;auto&quot; : decide to run fsck depending on the fstype(default) &quot;force&quot; : always run fsck regardless of the fstype &quot;no&quot; : do not run fsck ever.</p>
<p>(optional, string, default &quot;auto&quot;)</p> <p><b>fast_stop</b></p>
<p>Normally, we expect no users of the filesystem and the stop operation to finish quickly. If you cannot control the filesystem users easily and want to prevent the stop action from failing, then set this parameter to &quot;no&quot; and add an appropriate timeout for the stop operation.</p><p>This defaults to &quot;no&quot; for GFS2 filesystems.</p>
<p>(optional, boolean, default no)</p> <p><b>force_clones</b></p>
<p>The use of a clone setup for local filesystems is forbidden by default. For special setups like glusterfs, cloning a mount of a local device with a filesystem like ext4 or xfs independently on several nodes is a valid use case.</p><p>Only set this to &quot;true&quot; if you know what you are doing!</p>
<p>(optional, boolean, default false)</p> <p><b>force_unmount</b></p>
<p>This option allows specifying how to handle processes that are currently accessing the mount directory.</p><p>&quot;true&quot; : Kill processes accessing mount point &quot;safe&quot; : Kill processes accessing mount point using methods that avoid functions that could potentially block during process detection &quot;false&quot; : Do not kill any processes.</p>
<p>You may add one or more comma separated modifiers &quot;[no]move&quot;, &quot;[no]xargs&quot;, &quot;[no]ps&quot;. For example:</p>
<p>&quot;true,xargs,nops&quot;: find processes using system tools, then kill them &quot;simultaneously&quot; using &quot;xargs kill&quot;, do not bother to show process details.</p>
<p>&quot;safe,move,noxargs,ps&quot;: move the mount first, then find processes by walking /proc/ &quot;manually&quot;, then show process details and kill them individually in a loop.</p>
<p>&quot;safe,move,xargs,ps&quot;: move the mount first, then find processes by walking /proc/ &quot;manually&quot;, then use &quot;xargs ps&quot; to show process details before using &quot;xargs kill&quot; to get rid of them.</p>
<p>If you have modifiers that contradict each other, the last mentioned wins, &quot;ps,nops&quot; results in nops.</p>
<p>The 'safe' option uses shell logic to walk the /proc/&lt;pid&gt;/ directories for pids using the mount point while the default option uses the fuser cli tool. fuser is known to perform operations that can potentially block if unresponsive nfs mounts are in use on the system.</p>
<p>If new users of the file system are being spawned continuously by unmanaged 3rd party apps, we likely never win the race and the file system will be kept busy. Which may result in a timeout and stop failure, potentially escalating to hard-reset of this node via fencing.</p>
<p>The 'move' option tries to &quot;mount --move&quot; the mount point somewhere those &quot;rogue apps&quot; do not expect it, then proceed to kill current users and attempt to umount.</p>
<p>For 'move' to work, you will have to make sure the mount point does not reside under a shared mount, for example by mount -o bind,private /mount /mount before mounting /mount/point.</p>
<p>(optional, string, default &quot;true&quot;)</p> <p><b>term_signals</b></p>
<p>Signals (names or numbers, whitespace separated) to send processes during graceful termination phase in stop-action.</p><p>(optional, string, default &quot;TERM&quot;)</p> <p><b>kill_signals</b></p>
<p>Signals (names or numbers, whitespace separated) to send processes during forceful killing phase in stop-action.</p><p>(optional, string, default &quot;KILL&quot;)</p> <p><b>signal_delay</b></p>
<p>How many seconds to wait after sending term/kill signals to processes in stop-action.</p><p>(optional, string, default &quot;1&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 60s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 60s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 40s. Suggested interval: 20s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 5s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a Filesystem resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_Filesystem ocf:heartbeat:Filesystem \
  params \
    device=<i>string</i> \
    directory=<i>string</i> \
    fstype=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;40s&quot; interval=&quot;20s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a Filesystem resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_Filesystem ocf:heartbeat:Filesystem \
  device=<i>string</i> \
  directory=<i>string</i> \
  fstype=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;40s&quot; interval=&quot;20s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
