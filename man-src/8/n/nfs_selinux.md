---
title: "nfs_selinux(8)"
name: "nfs_selinux"
section: "8"
letter: "n"
url: "/docs/linux/man/8-nfs_selinux/"
description: "nfs_selinux – Security Enhanced Linux Policy for NFS"
---

<p>nfs_selinux – Security Enhanced Linux Policy for NFS</p> <h2>DESCRIPTION</h2>
<p>Security Enhanced Linux secures the NFS server via flexible mandatory access control.</p> <h2>BOOLEANS</h2>
<p>SELinux policy is customizable based on the least level of access required. SELinux can be configured to not allow NFS to share files. If you want to share NFS partitions, and only allow read-only access to those NFS partitions, turn the nfs_export_all_ro boolean on:</p>

<dl> 
<dt>setsebool -P nfs_export_all_ro 1</dt> 
 
<dt>If you want to share files read/write you must set the nfs_export_all_rw boolean.</dt> 
 
<dt>setsebool -P nfs_export_all_rw 1</dt> 
 
<dt>These booleans are not required when files to be shared are labeled with the public_content_t or public_content_rw_t types. NFS can share files labeled with the public_content_t or public_content_rw_t types even if the nfs_export_all_ro and nfs_export_all_rw booleans are off.</dt> 
 
<dt>If you want to use a remote NFS server for the home directories on this machine, you must set the use_nfs_home_dirs boolean:</dt> 
 
<dt>setsebool -P use_nfs_home_dirs 1</dt> 
 
<dt>system-config-selinux is a GUI tool available to customize SELinux policy settings.</dt> 

</dl> <h2>AUTHOR</h2>
<p>This manual page was written by Dan Walsh &lt;dwalsh@redhat.com&gt;.</p>
 <h2>SEE ALSO</h2>
<p><a href="/docs/linux/man/8-selinux/">selinux</a>(8), <a href="/docs/linux/man/1-chcon/">chcon</a>(1), <a href="/docs/linux/man/8-setsebool/">setsebool</a>(8)</p>
