---
title: "llapi_quotactl(3)"
name: "llapi_quotactl"
section: "3"
letter: "l"
url: "/docs/linux/man/3-llapi_quotactl/"
description: "llapi_quotactl – manipulate disk quotas on a Lustre filesystem"
---

<p>llapi_quotactl – manipulate disk quotas on a Lustre filesystem</p> <h2>SYNOPSIS</h2>
<pre><code>#include &lt;lustre/lustreapi.h&gt;
int llapi_quotactl(char *mnt, struct if_quotactl *qctl);
struct if_quotactl {
__u32                   qc_cmd;
__u32                   qc_type;
__u32                   qc_id;
__u32                   qc_stat;
struct obd_dqinfo       qc_dqinfo;
struct obd_dqblk        qc_dqblk;
char                    obd_type[16];
struct obd_uuid         obd_uuid;
};
struct obd_dqblk {
__u64 dqb_bhardlimit;
__u64 dqb_bsoftlimit;
__u64 dqb_curspace;
__u64 dqb_ihardlimit;
__u64 dqb_isoftlimit;
__u64 dqb_curinodes;
__u64 dqb_btime;
__u64 dqb_itime;
__u32 dqb_valid;
__u32 padding;
};
struct obd_dqinfo {
__u64 dqi_bgrace;
__u64 dqi_igrace;
__u32 dqi_flags;
__u32 dqi_valid;
};
struct obd_uuid {
char uuid[40];
};</code></pre><h2>DESCRIPTION</h2>
<p>The <b>llapi_quotactl()</b> function manipulates disk quotas on a Lustre filesystem <i>mnt</i>. <i>qc_cmd</i> indicates a command to be applied to <b>UID</b> <i>qc_id</i> or <b>GID</b> <i>qc_id</i>.</p>
<dl> 
<dt><b>LUSTRE_Q_QUOTAON</b></dt> 
<dd>Turn on quotas for a Lustre filesystem. Deprecated as of 2.4.0. <i>qc_type</i> is USRQUOTA, GRPQUOTA or UGQUOTA (both user and group quotas). The quota files must exist; they are normally created with the <b>llapi_quotacheck</b>(3) call.</dd>
</dl>
<p>This call is restricted to the super-user.</p>
<dl> 
<dt><b>LUSTRE_Q_QUOTAOFF</b></dt> 
<dd>Turn off quotas for a Lustre filesystem. Deprecated as of 2.4.0. <i>qc_type</i> is USRQUOTA, GRPQUOTA or UGQUOTA (both user and group quotas).</dd>
</dl>
<p>This call is restricted to the super-user.</p>
<dl> 
<dt><b>LUSTRE_Q_GETQUOTA</b></dt> 
<dd>Get disk quota limits and current usage for user or group <i>qc_id</i>. <i>qc_type</i> is USRQUOTA or GRPQUOTA. <i>uuid</i> may be filled with OBD UUID string to query quota information from a specific node. <i>dqb_valid</i> may be set nonzero to query information only from MDS. If <i>uuid</i> is an empty string and <i>dqb_valid</i> is zero then clusterwide limits and usage are returned. On return <i>obd_dqblk</i> contains the requested information (block limits unit is kilobyte). <i>dqb_btime</i> and <i>dqb_itime</i> are block and inode softlimit grace period expiration timestamps for the requested user or group.</dd>
</dl>
<p>Quotas must be turned on before using this command.</p>
<dl> 
<dt><b>LUSTRE_Q_SETQUOTA</b></dt> 
<dd>Set disk quota limits for user or group <i>qc_id</i>. <i>qc_type</i> is USRQUOTA or GRPQUOTA. <i>dqb_valid</i> must be set to QIF_ILIMITS, QIF_BLIMITS or QIF_LIMITS (both inode limits and block limits) dependent on updating limits. <i>obd_dqblk</i> must be filled with limits values (as set in <i>dqb_valid</i>, block limits unit is kilobyte).</dd>
</dl>
<p>Quotas must be turned on before using this command.</p>
<dl> 
<dt><b>LUSTRE_Q_GETINFO</b></dt> 
<dd>Get information about quotas. <i>qc_type</i> is either USRQUOTA or GRPQUOTA. On return <i>dqi_igrace</i> is the default inode grace period duration for all users or all groups (in seconds), <i>dqi_bgrace</i> is the default block grace period duration for all users or all groups (in seconds), <i>dqi_flags</i> is not used by the current Lustre version.</dd> 
<dt><b>LUSTRE_Q_SETINFO</b></dt> 
<dd>Set quota information (like grace times). <i>qc_type</i> is either USRQUOTA or GRPQUOTA. <i>dqi_igrace</i> is inode grace time (in seconds), <i>dqi_bgrace</i> is block grace time (in seconds), <i>dqi_flags</i> is not used by the current Lustre version and must be zeroed.</dd>
</dl> <h2>RETURN VALUES</h2>
<p><b>llapi_quotactl()</b> returns:</p>
<dl> 
<dt>0</dt> 
<dd>on success.</dd> 
<dt>-1</dt> 
<dd>on failure and sets <b>errno</b> to indicate the error.</dd>
</dl> <h2>ERRORS</h2>
<dl> 
<dt><small>EFAULT</small></dt> 
<dd><i>qctl</i> is invalid.</dd> 
<dt><b>ENOSYS</b></dt> 
<dd>The kernel or Lustre modules have not been compiled with the <b>QUOTA</b> option.</dd> 
<dt><b>ENOMEM</b></dt> 
<dd>Insufficient memory to complete operation.</dd> 
<dt><b>ENOTTY</b></dt> 
<dd><i>qc_cmd</i> is invalid.</dd> 
<dt><b>EBUSY</b></dt> 
<dd>Cannot process during quotacheck.</dd> 
<dt><b>ENOENT</b></dt> 
<dd><i>uuid</i> does not correspond to OBD or <i>mnt</i> does not exist</dd> 
<dt><b>EPERM</b></dt> 
<dd>The call is privileged and the caller was not the super-user.</dd> 
<dt><b>ESRCH</b></dt> 
<dd>No disk quota is found for the indicated user.</dd>
<dd>Quotas have not been turned on for this filesystem.</dd></dl> <h2>AVAILABILITY</h2>
<p><b>llapi_quotactl()</b> is part of the <b>lustre</b>(7) user application interface library since release 2.4.0</p> <h2>SEE ALSO</h2>
<p><b>lfs</b>(1), <b>lustre</b>(7), <b>lustreapi</b>(7)</p>
