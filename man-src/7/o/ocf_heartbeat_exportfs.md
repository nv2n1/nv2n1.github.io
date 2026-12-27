---
title: "ocf_heartbeat_exportfs(7)"
name: "ocf_heartbeat_exportfs"
section: "7"
letter: "o"
url: "/docs/linux/man/7-ocf_heartbeat_exportfs/"
description: "ocf_heartbeat_exportfs – Manages NFS exports"
---

<p>ocf_heartbeat_exportfs – Manages NFS exports</p> <h2>SYNOPSIS</h2>
<pre><code>exportfs [start | stop | monitor | meta-data | validate-all]</code></pre><h2>DESCRIPTION</h2>
<p>Exportfs uses the exportfs command to add/remove nfs exports. It does NOT manage the nfs server daemon. It depends on Linux specific NFS implementation details, so is considered not portable to other platforms yet.</p> <h2>SUPPORTED PARAMETERS</h2>
<p><b>clientspec</b></p>
<p>The client specification allowing remote machines to mount the directory (or directories) over NFS.</p><p>Note: it follows the format defined in &quot;man exportfs&quot;. For example, in the use case to export the directory(-ies) for multiple subnets, please do config a dedicated primitive for each subnet CIDR ip address, and do not attempt to use multiple CIDR ip addresses in a space separated list, like in /etc/exports.</p>
<p>(required, string, no default)</p> <p><b>options</b></p>
<p>The options to pass to exportfs for the exported directory or directories.</p><p>(optional, string, no default)</p> <p><b>directory</b></p>
<p>The directory or directories to be exported using NFS. Multiple directories are separated by white space.</p><p>(required, string, no default)</p> <p><b>fsid</b></p>
<p>The fsid option to pass to exportfs. This can be a unique positive integer, a UUID (assuredly sans comma characters), or the special string &quot;root&quot; which is functionally identical to numeric fsid of 0. If multiple directories are being exported, then they are assigned ids sequentially starting with this fsid (fsid, fsid+1, fsid+2, ...). Obviously, in that case the fsid must be an integer. 0 (root) identifies the export as the root of an NFSv4 pseudofilesystem -- avoid this setting unless you understand its special status. This value will override any fsid provided via the options parameter.</p><p>(optional, string, no default)</p> <p><b>unlock_on_stop</b></p>
<p>Relinquish NFS locks associated with this filesystem when the resource stops. Enabling this parameter is highly recommended unless the path exported by this exportfs resource is also exported by a different resource.</p><p>Note: Unlocking is only possible on Linux systems where /proc/fs/nfsd/unlock_filesystem exists and is writable. If your system does not fulfill this requirement (on account of having an nonrecent kernel, for example), you may set this parameter to 0 to silence the associated warning.</p>
<p>(optional, boolean, default 1)</p> <p><b>wait_for_leasetime_on_stop</b></p>
<p>When stopping (unexporting), wait out the NFSv4 lease time. Only after all leases have expired does the NFS kernel server relinquish all server-side handles on the exported filesystem. If this exportfs resource manages an export that resides on a mount point designed to fail over along with the NFS export itself, then enabling this parameter will ensure such failover is working properly. Note that when this parameter is set, your stop timeout MUST accommodate for the wait period. This parameter is safe to disable if none of your NFS clients are using NFS version 4 or later.</p><p>(optional, boolean, default 0)</p> <p><b>rmtab_backup</b></p>
<p>Back up those entries from the NFS rmtab that apply to the exported directory, to the specified backup file. The filename is interpreted as relative to the exported directory. This backup is required if clients are connecting to the export via NFSv3 over TCP. Note that a configured monitor operation is required for this functionality.</p><p>To disable rmtab backups, set this parameter to the special string &quot;none&quot;.</p>
<p>(optional, string, default &quot;.rmtab&quot;)</p> <h2>SUPPORTED ACTIONS</h2>
<p>This resource agent supports the following actions (operations):</p>
<p><b>start</b></p>
<p>Starts the resource. Suggested minimum timeout: 40s.</p>
<p><b>stop</b></p>
<p>Stops the resource. Suggested minimum timeout: 120s.</p>
<p><b>monitor</b></p>
<p>Performs a detailed status check. Suggested minimum timeout: 20s. Suggested interval: 10s.</p>
<p><b>meta-data</b></p>
<p>Retrieves resource agent metadata (internal use only). Suggested minimum timeout: 5s.</p>
<p><b>validate-all</b></p>
<p>Performs a validation of the resource configuration. Suggested minimum timeout: 30s.</p> <h2>EXAMPLE CRM SHELL</h2>
<p>The following is an example configuration for a exportfs resource using the <b>crm</b>(8) shell:</p>
 <pre>primitive p_exportfs ocf:heartbeat:exportfs \
  params \
    clientspec=<i>string</i> \
    directory=<i>string</i> \
  op monitor depth=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>EXAMPLE PCS</h2>
<p>The following is an example configuration for a exportfs resource using <b><a href="/docs/linux/man/8-pcs/">pcs</a></b>(8)</p>
 <pre>pcs resource create p_exportfs ocf:heartbeat:exportfs \
  clientspec=<i>string</i> \
  directory=<i>string</i> \
  op monitor OCF_CHECK_LEVEL=&quot;0&quot; timeout=&quot;20s&quot; interval=&quot;10s&quot; </pre> <h2>SEE ALSO</h2>
<p><b>http://clusterlabs.org/</b></p> <h2>AUTHOR</h2>
<p><b>ClusterLabs contributors (see the resource agent source for information about individual authors)</b></p>
