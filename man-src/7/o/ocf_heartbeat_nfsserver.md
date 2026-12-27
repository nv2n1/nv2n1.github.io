---
title: "ocf_heartbeat_nfsserver(7)"
name: "ocf_heartbeat_nfsserver"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_nfsserver/"
description: "ocf_heartbeat_nfsserver – Manages an NFS server"
---

<p>ocf_heartbeat_nfsserver – Manages an NFS server</p> <h2>SYNOPSIS</h2>
<pre><code>nfsserver [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Nfsserver helps one to manage the Linux nfs server as a failover-able resource in Linux-HA. It depends on Linux specific NFS implementation details, so is considered not portable to other platforms yet.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>nfs_init_script</b></p>
<p>The default init script shipped with the Linux distro. The nfsserver resource agent offloads the start/stop/monitor work to the init script because the procedure to start/stop/monitor nfsserver varies on different Linux distro. In the event that this option is not set, this agent will attempt to use an init script at this location, /etc/init.d/nfsserver, or detect a systemd unit-file to use in the event that no init script is detected.</p><p>(optional, string, default &quot;auto detected&quot;)</p> <p><b>nfsv4_only</b></p>
<p>Run in NFSv4 only mode (rpc-statd and rpcbind services masked).</p><p>(optional, boolean, default false)</p> <p><b>nfs_no_notify</b></p>
<p>Do not send reboot notifications to NFSv3 clients during server startup.</p><p>(optional, boolean, default false)</p> <p><b>nfs_notify_foreground</b></p>
<p>Keeps the sm-notify attached to its controlling terminal and running in the foreground.</p><p>(optional, boolean, default false)</p> <p><b>nfs_smnotify_retry_time</b></p>
<p>Specifies the length of sm-notify retry time, in minutes, to continue retrying notifications to unresponsive hosts. If this option is not specified, sm-notify attempts to send notifications for 15 minutes. Specifying a value of 0 causes sm-notify to continue sending notifications to unresponsive peers until it is manually killed.</p><p>(optional, integer, no default)</p> <p><b>nfs_server_scope</b></p>
<p>RFC8881, 8.4.2.1 State Reclaim:</p><p>If the server scope is different, the client should not attempt to reclaim locks. In this situation, no lock reclaim is possible. Any attempt to re-obtain the locks with non-reclaim operations is problematic since there is no guarantee that the existing filehandles will be recognized by the new server, or that if recognized, they denote the same objects. It is best to treat the locks as having been revoked by the reconfiguration event.</p>
<p>For lock reclaim to even be attempted, we have to define and set the same server scope for NFSD on all cluster nodes in the NFS failover cluster.</p>
<p>This agent won't &quot;guess&quot; a suitable server scope name for you, you need to explicitly specify this. But without it, NFSv4 lock reclaim after failover won't work properly. Suggested value: the failover &quot;service IP&quot;.</p>
<p>(optional, string, no default)</p> <p><b>nfs_ip</b></p>
<p>Comma separated list of floating IP addresses used to access the nfs service</p><p>(optional, string, no default)</p> <p><b>nfs_shared_infodir</b></p>
<p>The nfsserver resource agent will save nfs related information in this specific directory. And this directory must be able to fail-over before nfsserver itself.</p><p>(optional, string, no default)</p> <p><b>rpcpipefs_dir</b></p>
<p>The mount point for the sunrpc file system. Default is /var/lib/nfs/rpc_pipefs. This script will mount (bind) nfs_shared_infodir on /var/lib/nfs/ (cannot be changed), and this script will mount the sunrpc file system on /var/lib/nfs/rpc_pipefs (default, can be changed by this parameter). If you want to move only rpc_pipefs/ (e.g. to keep rpc_pipefs/ local) from default, please set this value.</p><p>(optional, string, default &quot;/var/lib/nfs/rpc_pipefs&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 40s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 20s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a nfsserver resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_nfsserver ocf:heartbeat:nfsserver \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a nfsserver resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_nfsserver ocf:heartbeat:nfsserver \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
