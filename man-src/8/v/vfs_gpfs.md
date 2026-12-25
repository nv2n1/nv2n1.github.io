---
title: "vfs_gpfs(8)"
name: "vfs_gpfs"
section: "8"
letter: "v"
url: "/docs/linux/man/8-vfs_gpfs/"
description: "vfs_gpfs – gpfs specific samba extensions like acls"
---

<p>vfs_gpfs – gpfs specific samba extensions like acls</p> <h2>SYNOPSIS</h2>
<pre><code>vfs objects = gpfs</code></pre><h2>DESCRIPTION</h2>
<p>This VFS module is part of the <b><a href="/docs/linux/man/7-samba/">samba</a></b>(7) suite.</p>
<p>The gpfs VFS module is the home for all gpfs extensions that Samba requires for proper integration with GPFS. It uses the GPL library interfaces provided by GPFS.</p>
<p>Currently the gpfs vfs module provides extensions in following areas :</p> 
<p>•NFSv4 ACL Interfaces with configurable options for GPFS</p>

<p>•Kernel oplock support on GPFS</p>

<p>•Lease support on GPFS</p>
 <p>NOTE: This module follows the posix-acl behaviour and hence allows permission stealing via chown. Samba might allow at a later point in time, to restrict the chown via this module as such restrictions are the responsibility of the underlying filesystem than of Samba.</p>
<p>This module makes use of the smb.conf parameter <b>acl map full control</b>. When set to yes (the default), this parameter will add in the FILE_DELETE_CHILD bit on a returned ACE entry for a file (not a directory) that already contains all file permissions except for FILE_DELETE and FILE_DELETE_CHILD. This can prevent Windows applications that request GENERIC_ALL access from getting ACCESS_DENIED errors when running against a filesystem with NFSv4 compatible ACLs.</p>
<p>This module is stackable.</p>
<p>Since Samba 4.0 all options are per share options.</p> <h2>OPTIONS</h2>
<p>nfs4:mode = [ simple | special ]</p>
<p>Controls substitution of special IDs (OWNER@ and GROUP@) on NFS4 ACLs. The use of mode simple is recommended. In this mode only non inheriting ACL entries for the file owner and group are mapped to special IDs.</p><p>The following MODEs are understood by the module:</p> 
<p>•simple(default) - use OWNER@ and GROUP@ special IDs for non inheriting ACEs only.</p>

<p>•special(deprecated) - use OWNER@ and GROUP@ special IDs in ACEs for all file owner and group ACEs.</p>
 <p>nfs4:acedup = [dontcare|reject|ignore|merge]</p>
<p>This parameter configures how Samba handles duplicate ACEs encountered in NFS4 ACLs. They allow creating duplicate ACEs with different bits for same ID, which may confuse the Windows clients.</p><p>Following is the behaviour of Samba for different values :</p> 
<p>•dontcare - copy the ACEs as they come</p>

<p>•reject (deprecated) - stop operation and exit with error on ACL set op</p>

<p>•ignore (deprecated) - don't include the second matching ACE</p>

<p>•merge (default) - bitwise OR the 2 ace.flag fields and 2 ace.mask fields of the 2 duplicate ACEs into 1 ACE</p>
 <p>nfs4:chown = [yes|no]</p>
<p>This parameter allows enabling or disabling the chown supported by the underlying filesystem. This parameter should be enabled with care as it might leave your system insecure.</p><p>Some filesystems allow chown as a) giving b) stealing. It is the latter that is considered a risk.</p>
<p>Following is the behaviour of Samba for different values :</p> 
<p>•yes - Enable chown if as supported by the under filesystem</p>

<p>•no (default) - Disable chown</p>
 <p>gpfs:sharemodes = [ yes | no ]</p>
<p>Enable/Disable cross node sharemode handling for GPFS.</p>

<p>•yes(default) - propagate sharemodes across all GPFS nodes.</p>

<p>•no - do not propagate sharemodes across all GPFS nodes. This should only be used if the GPFS file system is exclusively exported by Samba. Access by local unix application or NFS exports could lead to corrupted files.</p>
 <p>gpfs:leases = [ yes | no ]</p>
<p>Enable/Disable cross node leases (oplocks) for GPFS. You should also set the oplocks and kernel oplocks options to the same value.</p>

<p>•yes(default) - propagate leases across all GPFS nodes.</p>

<p>•no - do not propagate leases across all GPFS nodes. This should only be used if the GPFS file system is exclusively exported by Samba. Access by local unix application or NFS exports could lead to corrupted files.</p>
 <p>gpfs:hsm = [ yes | no ]</p>
<p>Enable/Disable announcing if this FS has HSM enabled.</p>

<p>•no(default) - Do not announce HSM.</p>

<p>•yes - Announce HSM.</p>
 <p>gpfs:recalls = [ yes | no ]</p>
<p>When this option is set to no, an attempt to open an offline file will be rejected with access denied. This helps preventing recall storms triggered by careless applications like Finder and Explorer.</p>

<p>•yes(default) - Open files that are offline. This will recall the files from HSM.</p>

<p>•no - Reject access to offline files with access denied. This will prevent recalls of files from HSM. Using this setting also requires gpfs:hsm to be set to yes.</p>
 <p>gpfs:getrealfilename = [ yes | no ]</p>
<p>Enable/Disable usage of the gpfs_get_realfilename_path() function. This improves the casesensitive wildcard file name access.</p>

<p>•yes(default) - use gpfs_get_realfilename_path().</p>

<p>•no - do not use gpfs_get_realfilename_path(). It seems that gpfs_get_realfilename_path() doesn't work on AIX.</p>
 <p>gpfs:winattr = [ yes | no ]</p>
<p>Enable/Disable usage of the windows attributes in GPFS. GPFS is able to store windows file attributes e.g. HIDDEN, READONLY, SYSTEM and others natively. That means Samba doesn't need to map them to permission bits or extended attributes.</p>

<p>•no(default) - do not use GPFS windows attributes.</p>

<p>•yes - use GPFS windows attributes.</p>
 <p>gpfs:acl = [ yes | no ]</p>
<p>This option lets Samba use or ignore GPFS ACLs.</p>

<p>•yes(default) - use GPFS ACLs.</p>

<p>•no - do not use GPFS ACLs and pass everything to the next SMB_VFS module.</p>
 <p>gpfs:check_fstype = [ yes | no ]</p>
<p>Check for a mounted GPFS file system on access to a SMB share.</p>

<p>•yes(default) - Check that the SMB share path is on a GPFS file system. Share access will be denied when a different file system is found.</p>

<p>•no - skip check for GPFS file system on SMB share path.</p>
 <p>gpfs:dfreequota = [ yes | no ]</p>
<p>Adjust reporting of the size and free space of a share according to quotas. If this setting is &quot;yes&quot;, a request for size and free space will also evaluate the user quota of the user requesting the data and the group quota of the primary group of the user. Fileset quotas are not queried, since GPFS already provides the option --dfreequota to reflect the fileset quota in the free space query. Please use that option to include fileset quotas in the reported disk space.</p><p>If any of the soft or hard quota limits has been reached, the free space will be reported as 0. If a quota is in place, but the limits have not been reached, the free space will be reported according to the space left in the quota. If more than one quota applies the free space will be reported as the smallest space left in those quotas. The size of the share will be reported according to the quota usage. If more than one quota applies, the smallest size will be reported for the share size according to these quotas.</p> 
<p>•yes - include the quotas when reporting the share size and free space</p>

<p>•no(default) - do not include quotas, simply report the size and free space of the file system</p>
 <p>gpfs:settimes = [ yes | no ]</p>
<p>Use the gpfs_set_times API when changing the timestamps of a file or directory. If the GPFS API is not available the old method of using utime and the GPFS winattr call will be used instead.</p>

<p>•yes(default) - Use gpfs_set_times. Fall back to utime and winattr when it is not available.</p>

<p>•no - Do not use gpfs_set_times.</p>
 <p>gpfs:clamp_invalid_times = [ yes | no ]</p>
<p>GPFS stores timestamps using 32-bit unsigned integers for the seconds component. When using gpfs:settimes = yes, this module validates times that clients attempt to set are within the supported GPFS range between 0 and UINT32_MAX. If a timestamp is outside of this range, the client request is rejected. To cope with clients setting eg temporary timestamps outside the valid range, this parameter can be used to clamp the client timestamp to the allowed range. Times before Thu Jan 1 12:00:00 AM UTC 1970 (the UNIX epock) are then set to Thu Jan 1 12:00:00 AM UTC 1970, times after Sun Feb 7 06:28:15 AM UTC 2106 will be set to Sun Feb 7 06:28:15 AM UTC 2106.</p>

<p>•no(default) - Fail request with invalid time.</p>

<p>•yes - clamp invalid times to 0 or UINT32_MAX.</p>
 <p>gpfs:syncio = [yes|no]</p>
<p>This parameter makes Samba open all files with O_SYNC. This triggers optimizations in GPFS for workloads that heavily share files.</p><p>Following is the behaviour of Samba for different values:</p> 
<p>•yes - Open files with O_SYNC</p>

<p>•no (default) - Open files as normal Samba would do</p>
 <h2>EXAMPLES</h2>
<p>A GPFS mount can be exported via Samba as follows :</p>
 <pre>        <i>[samba_gpfs_share]</i>
	<b>vfs objects = gpfs</b>
	<b>path = /test/gpfs_mount</b>
	<b>nfs4: mode = special</b>
	<b>nfs4: acedup = merge</b></pre> <h2>CAVEATS</h2>
<p>Depending on the version of gpfs, the libgpfs_gpl library or the libgpfs library is needed at runtime by the gpfs VFS module: Starting with gpfs 3.2.1 PTF8, the complete libgpfs is available as open source and libgpfs_gpl does no longer exist. With earlier versions of gpfs, only the libgpfs_gpl library was open source and could be used at run time.</p>
<p>At build time, only the header file gpfs_gpl.h is required, which is a symlink to gpfs.h in gpfs versions newer than 3.2.1 PTF8.</p> <h2>VERSION</h2>
<p>This man page is part of version 4.24.7-Ubuntu-4.24.7+dfsg-1ubuntu1 of the Samba suite.</p> <h2>AUTHOR</h2>
<p>The original Samba software and related utilities were created by Andrew Tridgell. Samba is now developed by the Samba Team as an Open Source project similar to the way the Linux kernel is developed.</p>
<p>The GPFS VFS module was created with contributions from Volker Lendecke and the developers at IBM.</p>
<p>This manpage was created by the IBM FSCC team</p>
