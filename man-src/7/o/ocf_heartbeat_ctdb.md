---
title: "ocf_heartbeat_ctdb(7)"
name: "ocf_heartbeat_ctdb"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_ctdb/"
description: "ocf_heartbeat_CTDB – CTDB Resource Agent"
---

<p>ocf_heartbeat_CTDB – CTDB Resource Agent</p> <h2>SYNOPSIS</h2>
<pre><code>CTDB [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>This resource agent manages CTDB, allowing one to use Clustered Samba in a Linux-HA/Pacemaker cluster. You need a shared filesystem (e.g. OCFS2 or GFS2) on which the CTDB lock will be stored. Create /etc/ctdb/nodes containing a list of private IP addresses of each node in the cluster, then configure this RA as a clone. This agent expects the samba and windbind resources to be managed outside of CTDB's control as a separate set of resources controlled by the cluster manager. The optional support for enabling CTDB management of these daemons will be depreciated.</p>
<p>For more information see http://linux-ha.org/wiki/CTDB_(resource_agent)</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>ctdb_recovery_lock</b></p>
<p>The location of a shared lock file or helper binary, common across all nodes. See CTDB documentation for details.</p><p>(unique, required, string, no default)</p> <p><b>ctdb_manages_samba</b></p>
<p>Should CTDB manage starting/stopping the Samba service for you? This will be deprecated in future, in favor of configuring a separate Samba resource.</p><p>(optional, boolean, default no)</p> <p><b>ctdb_manages_winbind</b></p>
<p>Should CTDB manage starting/stopping the Winbind service for you? This will be deprecated in future, in favor of configuring a separate Winbind resource.</p><p>(optional, boolean, default no)</p> <p><b>ctdb_service_smb</b></p>
<p>Name of smb init script. Only necessary if CTDB is managing Samba directly. Will usually be auto-detected.</p><p>(optional, string, no default)</p> <p><b>ctdb_service_nmb</b></p>
<p>Name of nmb init script. Only necessary if CTDB is managing Samba directly. Will usually be auto-detected.</p><p>(optional, string, no default)</p> <p><b>ctdb_service_winbind</b></p>
<p>Name of winbind init script. Only necessary if CTDB is managing Winbind directly. Will usually be auto-detected.</p><p>(optional, string, no default)</p> <p><b>ctdb_samba_skip_share_check</b></p>
<p>If there are very many shares it may not be feasible to check that all of them are available during each monitoring interval. In that case this check can be disabled.</p><p>(optional, boolean, default yes)</p> <p><b>ctdb_monitor_free_memory</b></p>
<p>If the amount of free memory drops below this value the node will become unhealthy and ctdb and all managed services will be shutdown. Once this occurs, the administrator needs to find the reason for the OOM situation, rectify it and restart ctdb with &quot;service ctdb start&quot;. With CTDB 4.4.0 and later this parameter is ignored.</p><p>(optional, integer, default 100)</p> <p><b>ctdb_start_as_disabled</b></p>
<p>When set to yes, the CTDB node will start in DISABLED mode and not host any public ip addresses.</p><p>(optional, boolean, default no)</p> <p><b>ctdb_config_dir</b></p>
<p>The directory containing various CTDB configuration files. The &quot;nodes&quot; and &quot;notify.sh&quot; scripts are expected to be in this directory.</p><p>(optional, string, default &quot;/etc/ctdb&quot;)</p> <p><b>ctdb_binary</b></p>
<p>Full path to the CTDB binary.</p><p>(optional, string, default &quot;/usr/bin/ctdb&quot;)</p> <p><b>ctdbd_binary</b></p>
<p>Full path to the CTDB cluster daemon binary.</p><p>(optional, string, default &quot;/usr/sbin/ctdbd&quot;)</p> <p><b>ctdb_socket</b></p>
<p>Full path to the domain socket that ctdbd will create, used for local clients to attach and communicate with the ctdb daemon. With CTDB 4.9.0 and later the socket path is hardcoded at build time, so this parameter is ignored.</p><p>(unique, optional, string, default &quot;/run/ctdb/ctdbd.socket&quot;)</p> <p><b>ctdb_dbdir</b></p>
<p>The directory to put the local CTDB database files in. Persistent database files will be put in ctdb_dbdir/persistent.</p><p>(unique, optional, string, default &quot;/var/run&quot;)</p> <p><b>ctdb_logfile</b></p>
<p>Full path to log file. To log to syslog instead, use the value &quot;syslog&quot;.</p><p>(optional, string, default &quot;/var/log/ctdb/log.ctdb&quot;)</p> <p><b>ctdb_rundir</b></p>
<p>Full path to ctdb runtime directory, used for storage of socket lock state.</p><p>(optional, string, default &quot;/run/ctdb&quot;)</p> <p><b>ctdb_timeout</b></p>
<p>Indicates that ctdb should wait up to TIMEOUT seconds for a response to most commands sent to the CTDB daemon.</p><p>(unique, optional, integer, default 10)</p> <p><b>ctdb_debuglevel</b></p>
<p>What debug level to run at (0-10). Higher means more verbose.</p><p>(optional, integer, default 2)</p> <p><b>ctdb_max_open_files</b></p>
<p>Maximum number of open files (for ulimit -n)</p><p>(optional, integer, no default)</p> <p><b>smb_conf</b></p>
<p>Path to default samba config file. Only necessary if CTDB is managing Samba.</p><p>(optional, string, default &quot;/etc/samba/smb.conf&quot;)</p> <p><b>smb_private_dir</b></p>
<p>The directory for smbd to use for storing such files as smbpasswd and secrets.tdb. Old versions of CTBD (prior to 1.0.50) required this to be on shared storage. This parameter should not be set for current versions of CTDB, and only remains in the RA for backwards compatibility.</p><p>(unique, optional, string, no default)</p> <p><b>smb_passdb_backend</b></p>
<p>Which backend to use for storing user and possibly group information. Only necessary if CTDB is managing Samba.</p><p>(optional, string, default &quot;tdbsam&quot;)</p> <p><b>smb_idmap_backend</b></p>
<p>Which backend to use for SID/uid/gid mapping. Only necessary if CTDB is managing Samba.</p><p>(optional, string, default &quot;tdb2&quot;)</p> <p><b>smb_fileid_algorithm</b></p>
<p>Which fileid:algorithm to use with vfs_fileid. The correct value depends on which clustered filesystem is in use, e.g.: for OCFS2, this should be set to &quot;fsid&quot;. Only necessary if CTDB is managing Samba.</p><p>(optional, string, no default)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 90s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 100s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a CTDB resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_CTDB ocf:heartbeat:CTDB \
  params \
    ctdb_recovery_lock=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; depth=&quot;0&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a CTDB resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_CTDB ocf:heartbeat:CTDB \
  ctdb_recovery_lock=<i>string</i> \
  op monitor timeout=&quot;20s&quot; interval=&quot;10s&quot; OCF_CHECK_LEVEL=&quot;0&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
